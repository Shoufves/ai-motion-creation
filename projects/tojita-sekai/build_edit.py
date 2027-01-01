"""Build the silent VSE project in Blender 4.3. Only run in an empty background process."""
import csv
from pathlib import Path
import bpy


def build(folder):
    dest = folder / "Tojita-Sekai.blend"
    if not bpy.app.background or bpy.data.filepath or dest.exists():
        raise RuntimeError("Use a fresh background process and an empty output path")
    with (folder / "edit.csv").open(encoding="utf8", newline="") as fp:
        rows = list(csv.DictReader(fp))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.name = "Tojita Sekai | Silent edit"
    s.render.fps = 30
    s.render.fps_base = 1
    s.frame_start, s.frame_end = 0, 12569
    s.render.resolution_x, s.render.resolution_y = 960, 540
    s.render.resolution_percentage = 100
    s.render.use_sequencer = True
    s.render.use_overwrite = False
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = "//renders/frame_"
    s.view_settings.view_transform = "Standard"
    s.view_settings.look = "None"
    s.sequencer_colorspace_settings.name = "sRGB"
    s.render.dither_intensity = 0
    seq = s.sequence_editor_create()
    last = {2: 0, 3: 0}
    for row in rows:
        ch, start, end = map(int, (row["channel"], row["start"], row["end"]))
        path = (folder / row["path"]).resolve()
        if path.parent != folder / "media" or not path.is_file():
            raise ValueError(path.name)
        if not last[ch] <= start < end <= 12570 or (ch == 2 and last[ch] != start):
            raise ValueError(row)
        last[ch] = end
        clip = seq.sequences.new_movie(row["name"], str(path), ch, start)
        if clip.frame_final_end != end or clip.channel != ch:
            raise ValueError((path.name, clip.frame_duration, end-start))
        clip.filepath = "//" + row["path"]
        clip.blend_type = "REPLACE"
        clip.select = False
        clip.color_tag = "COLOR_05" if ch == 2 else "COLOR_02"
        s.timeline_markers.new(row["name"], frame=start)
    if last[2] != 12570 or len(rows) != 19:
        raise ValueError("Incomplete edit")
    for frame, label in [(9432,"Memory II"), (9469,"Memory III"), (9503,"Memory IV"),
                         (10531,"Reverse to thrust"), (12439,"Credits")]:
        s.timeline_markers.new(label, frame=frame)
    for i, name in enumerate(["Audio | add your own", "Base | 01-10", "Final | 9 inserts"], 1):
        seq.channels[i].name = name
    s.frame_set(0)
    if bpy.context.screen:
        area = max(bpy.context.screen.areas, key=lambda a: a.width * a.height)
        area.type = "SEQUENCE_EDITOR"
        area.spaces.active.view_type = "SEQUENCER_PREVIEW"
    bpy.ops.wm.save_as_mainfile(filepath=str(dest), compress=False, relative_remap=False)


if __name__ == "__main__":
    build(Path(__file__).resolve().parent)
