"""Build the current continuous review cut. Run with -B -X utf8."""
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT / "PV/runtime"))
import av
import cv2
import imageio_ffmpeg
import numpy as np

ROOT = Path("production")
FILM = ROOT / "完整版/Tojita_Sekai.mp4"
WAV = PROJECT / "PV/edit/Tojita_Sekai.wav"
# Exclusive global end frame, source. The first two sections share a subtitle across F1020.
SOURCES = [
    (3450, "Polish/Film/Opening.mp4"),
    (4320, "03/Recast/Film/TS03_Anchorage.mp4"),
    (5490, "Polish/Film/Tide.mp4"),
    (6870, "Polish/Film/Variation.mp4"),
    (8010, "06/Fold/Film/TS06_Caesura.mp4"),
]
FPS = 30
SAMPLES = 44100 // FPS
FF = [imageio_ffmpeg.get_ffmpeg_exe(), "-nostdin", "-v", "error", "-xerror"]


def inspect(path, count):
    with av.open(str(path)) as clip:
        s = clip.streams.video[0]
        if (s.name, s.width, s.height, s.pix_fmt, s.average_rate) != ("h264", 1920, 1080, "yuv420p", FPS):
            raise ValueError(f"Unexpected format: {path}")
        if s.frames != count or s.start_time != 0 or s.duration * s.time_base * FPS != count:
            raise ValueError(f"Unexpected video duration: {path}")


def assemble(work, output):
    manifest = ["ffconcat version 1.0"]
    start = 0
    for end, name in SOURCES:
        src = ROOT / name
        inspect(src, end - start)
        # Strip all AAC priming packets before concat, including the first input.
        tmp = work / f"v{start}.mp4"
        subprocess.run([*FF, "-i", src, "-map", "0:v:0", "-c:v", "copy",
                        "-video_track_timescale", "90000", tmp], check=True)
        manifest += [f"file 'file:{tmp.as_posix()}'", f"duration {(end-start)/FPS:.9f}"]
        start = end
    frames = SOURCES[-1][0]
    subprocess.run([*FF, "-protocol_whitelist", "pipe,file", "-f", "concat", "-safe", "0",
                    "-i", "pipe:0", "-i", WAV, "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "copy", "-video_track_timescale", "90000",
                    "-af", f"atrim=end_sample={frames*SAMPLES},asetpts=PTS-STARTPTS",
                    "-c:a", "aac", "-b:a", "448k", "-aac_ms", "0", "-movie_timescale", "44100",
                    "-movflags", "+faststart", output],
                   input=("\n".join(manifest)+"\n").encode("utf8"), check=True)


def pictures(path):
    # Hash decoded pixels, not container metadata or repeated parameter sets.
    raw = subprocess.check_output([*FF, "-i", path, "-map", "0:v:0", "-fps_mode", "passthrough",
                                   "-f", "framehash", "-hash", "md5", "pipe:1"])
    hashes = []
    for row in raw.splitlines():
        if row.startswith(b"#"):
            continue
        _, _, pts, duration, _, digest = row.split(b",")
        if int(pts) != len(hashes) or int(duration) != 1:
            raise ValueError(f"Invalid frame time in {path}: {row}")
        hashes.append(digest.strip())
    return hashes


def audio(path, frames):
    data = subprocess.check_output([*FF, "-i", path, "-map", "0:a:0", "-af",
                                    f"atrim=end_sample={frames*SAMPLES}", "-f", "f32le", "pipe:1"])
    return np.frombuffer(data, "<f4").reshape(frames * SAMPLES, 2)


def verify(output):
    frames = SOURCES[-1][0]
    inspect(output, frames)
    with av.open(str(output)) as clip:
        a = clip.streams.audio[0]
        if (a.start_time, a.sample_rate, a.channels, a.duration*a.time_base*44100) != (0, 44100, 2, frames*SAMPLES):
            raise ValueError("Unexpected audio format or length")
    expected = []
    for end, name in SOURCES:
        print("Checking", name, flush=True)
        expected.extend(pictures(ROOT / name))
        if len(expected) != end:
            raise ValueError(f"Decoded length mismatch at {end}")
    print("Checking continuous decode", flush=True)
    for i, (src, dst) in enumerate(zip(expected, pictures(output), strict=True)):
        if src != dst:
            raise ValueError(f"First frame mismatch at {i}")
    ref, mix = audio(WAV, frames), audio(output, frames)
    checks = set(range(FPS, frames-3, FPS))
    for seam in [1020, 1530, 1575, 1650, 1749, 1774, 1788, 1815, 1831, 1846,
                 1867, 1874, 2007, 2865, 2933, 3028, 3193, 4517, 4561, 4574,
                 4587, 4631, 4660, 5316, 5317, 5351, 5360, 5373, 5382, 5386,
                 5391, 5395, 5404, 5417, 5421, 5426, 5430, 5435, 5443, 5476,
                 5614, 5683, 5684, 5734, 5761, 6879, 7159, 7370, 7427, 7440,
                 7500, 7524, 7575, 7581, 7634, 7692, 7704, 7797, 7818, 7860,
                 7902, 7945, 8005] + [end for end, _ in SOURCES]:
        checks.update(f for f in (seam-4, seam, seam+4) if 4 <= f <= frames-4)
    lowest = 1.0
    for f in sorted(checks):
        t = f*SAMPLES
        for ch in range(2):
            # Normalize over each candidate window so a rising attack cannot bias the lag.
            x = mix[t-4096:t+4096, ch][None, :]
            y = ref[t-5632:t+5632, ch][None, :]
            corr = cv2.matchTemplate(y, x, cv2.TM_CCORR_NORMED)[0]
            if corr.argmax() != 1536 or corr[1536] < .98:
                raise ValueError(f"Audio mismatch at {f}/{ch}: {corr.argmax()-1536}, {corr[1536]}")
            lowest = min(lowest, float(corr[1536]))
    print(frames, "identical frames;", len(checks), "stereo check points, min", lowest, flush=True)


if __name__ == "__main__":
    FILM.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=FILM.parent) as tmp:
        new = Path(tmp) / "review.mp4"
        assemble(Path(tmp), new)
        verify(new)
        if FILM.exists(): raise FileExistsError(FILM)
        if FILM.exists(): raise FileExistsError(FILM)
        new.rename(FILM)
    print(FILM, FILM.stat().st_size)
