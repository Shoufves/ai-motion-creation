"""Reopen one 4.3 scene and render exposure(s) without clobbering a prior pass."""
from stage import *
def expose(stem,directory,indices=None):
    p=OUT/(stem+'.blend')
    bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False)
    sc=bpy.context.scene
    prefix=WORK/directory
    prefix.mkdir(parents=True,exist_ok=True)
    sc.render.filepath=str(prefix/'####.png')
    sc.render.use_overwrite=False
    sc.render.use_persistent_data=True
    if not indices:indices=list(range(sc.frame_start,sc.frame_end+1))
    for f in indices:
        assert sc.frame_start<=f<=sc.frame_end
        out=prefix/f'{f}.png'
        if out.exists():continue
        sc.frame_set(f)
        sc.render.filepath=str(out)
        print(stem+' : '+str(f),flush=True)
        bpy.ops.render.render(write_still=True)
        assert out.is_file()
if __name__=='__main__':
    expose(*sys.argv[1:3],list(map(int,sys.argv[3:])))
