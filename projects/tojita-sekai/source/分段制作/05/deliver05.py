"""Extract the approved Ascent B body and encode original audio exactly once."""
import hashlib
import subprocess
from fractions import Fraction
from uuid import uuid4

from scipy.io.wavfile import read
from screen05 import WAV, FIRST, CUT, END
from ascent05 import FILM as FILM_DIR, LOOK, WORK, at, av

REVIEW = LOOK/'TS05_Ascent_B.mp4'

FILM = FILM_DIR/'TS05_Ascent.mp4'
RATE = 44100
LEFT, RIGHT = CUT*1470, END*1470


def packets(path, first):
    with av.open(str(path)) as movie:
        v = movie.streams.video[0]
        assert (v.width, v.height, v.average_rate, v.start_time) == (1920, 1080, 30, 0)
        assert v.frames == END-first and v.duration*v.time_base == Fraction(END-first, 30)
        audio = movie.streams.audio[0]
        assert (audio.rate, audio.channels, audio.start_time) == (RATE, 2, 0)
        assert audio.duration*audio.time_base*RATE == (END-first)*1470
        offset = Fraction(CUT-first, 30)
        data = []
        for pkt in movie.demux(v):
            if not pkt.size or pkt.pts*pkt.time_base < offset:
                continue
            if not data:
                assert pkt.is_keyframe and pkt.pts*pkt.time_base == offset
                assert (bytes(pkt)[4] & 31) == 5
            data.append((pkt.pts*pkt.time_base-offset, pkt.dts*pkt.time_base-offset,
                         pkt.duration*pkt.time_base, hashlib.sha256(bytes(pkt)).digest()))
        assert len(data) == END-CUT
        return v.codec_context.extradata, data


def publish():
    if FILM.exists():
        raise FileExistsError(FILM)
    sr, x = read(WAV, mmap=True)
    assert sr == RATE and x.shape[1] == 2 and len(x) >= RIGHT
    assert (LEFT, RIGHT) == (8070300, 10098900)
    with REVIEW.open('rb') as h:
        assert hashlib.file_digest(h, 'sha256').hexdigest() == '158dc53a8d00464ea09787fdf4ea19acc3a0422befe36b5977ae183b82bf214b'
    expected = packets(REVIEW, FIRST)
    temp = WORK/('Body_'+uuid4().hex+'.mp4')
    subprocess.run([at.imageio_ffmpeg.get_ffmpeg_exe(), '-hide_banner', '-loglevel', 'error', '-nostdin', '-n',
                    '-ss', str((CUT-FIRST)/30), '-i', str(REVIEW), '-i', str(WAV),
                    '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
                    '-af', f'atrim=start_sample={LEFT}:end_sample={RIGHT},asetpts=PTS-STARTPTS',
                    '-c:a', 'aac', '-b:a', '320k', '-movie_timescale', '44100',
                    '-movflags', '+faststart', str(temp)], check=True)
    assert packets(temp, CUT) == expected, 'Not the approved AVC stream or timestamps'
    FILM.parent.mkdir(exist_ok=True)
    if FILM.exists():
        raise FileExistsError(FILM)
    if FILM.exists(): raise FileExistsError(FILM)
    temp.rename(FILM)
    print(FILM, END-CUT, 'verified packets;', LEFT, RIGHT, 'audio range', flush=True)


if __name__ == '__main__':
    publish()
