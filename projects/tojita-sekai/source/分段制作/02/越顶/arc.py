"""Take the existing White Street camera over its apex. Only edits a new file."""
import sys
from pathlib import Path
from math import pi, sin, cos, radians
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.with_name('白街')))
import flight as street
from flight import bpy, np, cv, Vector, Quaternion, CubicSpline
import street_gl as painter

BASE=street.BASE.with_name('Overhead')
DIR=BASE/'Drone'
BLEND=DIR/'Overhead.blend'
for p in (DIR/'Tests',DIR/'Sharp',BASE/'Work',BASE/'Review'):
    p.mkdir(exist_ok=True,parents=True)

def camera(sc):
    cam=sc.camera
    # Global F, dolly, heading, continuous pitch (past 90 degrees), bank, lens, left turn.
    A=np.array([
        [1786,.43,39.54,10.17,-8.1,37.4,3.7,24.8,0],
        [1789,.23,40.3,11.3,-8.1,40.20,3.6,25.,0],
        [1797,-.38,42.60,14.04,-7.0,49.15,2.82,25.78,0],
        [1805,-.95,45.17,16.74,-5.77,64.3,.80,26.0,0],
        [1814,-1.18,48.45,19.62,-4.8,87.2,-2.66,25.6,0],
        [1823,-1.26,51.98,22.54,-4.46,108.9,-5.92,26.28,0],
        [1832,-1.34,54.21,24.62,-4.11,120.32,-6.4,27.54,.12],
        [1840,-1.59,55.61,25.58,-3.88,124.83,-4.62,28.1,1.82],
        [1850,-2.64,56.95,26.57,-3.7,128.41,-1.71,28.7,8.6],
        [1863,-4.12,57.36,27.08,-3.8,130.48,1.1,29.2,16.85],
        [1871,-4.53,57.56,27.30,-3.8,130.86,1.2,29.,18.1],
        [1893,-4.18,58.13,27.30,-3.8,131.44,.3,28.85,17.13]])
    curve=CubicSpline(A[:,0],A[:,1:])
    keys=[]
    for f in range(1788,1893):
        sc.frame_set(f)
        x,y,z,head,pitch,bank,lens,left=map(float,curve(f))
        orient=(Quaternion((0,0,1),-radians(head)) @ Quaternion((1,0,0),radians(90+pitch))
                @Quaternion((0,0,1),radians(bank))@Quaternion((0,1,0),radians(left)))
        if f<1797:
            t=(f-1788)/9
            k=t*t*(3.-2.*t)
            loc=cam.location.lerp(Vector((x,y,z)),k)
            orient=cam.rotation_quaternion.slerp(orient,k)
            lens=k*lens+(1-k)*cam.data.lens
        else:loc=Vector((x,y,z))
        keys.append((f,loc,orient,lens))
    for f,loc,q,mm in keys:
        cam.location=loc
        cam.rotation_quaternion=q
        cam.data.lens=mm
        cam.keyframe_insert('location',frame=f)
        cam.keyframe_insert('rotation_quaternion',frame=f)
        cam.data.keyframe_insert('lens',frame=f)
    for f,n in [(1788,'Continuation'),(1815,'Zenith'),(1831,'Direction'),(1847,'To the left'),(1868,'Reaching')]:
        sc.timeline_markers.new(n,frame=f)
    sc.frame_end=1891
    sc.frame_set(1801)
    sc.render.filepath=str(DIR/'Tests'/'View_')
    sc.name='White Street | Overhead'

def crown(sc):
    # Fine porcelain ribs turn the tower-tip collars into part of the false sky.
    g='11 Arc | Lintel'
    def U(u,depth):
        return Vector((u,56.58+.205*u-.0054*u*u+depth,53.6-.0124*u*u))
    for d,r,c in [(-.43,.056,'cfbdcd'),(.0,.212,'f9f6ec'),(.38,.035,'f7faff')]:
        street.path(g,[U(i,d) for i in np.linspace(-28.,28.,120)],r,c)
    for i in np.arange(-25.3,26.,4.6):
        pt=U(i,0)
        street.beam(g,U(i,-.455),U(i,.41),.11,'c4c5da')
        street.beam(g,pt-Vector((.24,.047,.0)),pt+Vector((.24,.047,0.)),.255,'fff7e0')
    for group in street.MESHES.values():
        group.link(sc)
    # The old Chalk image is packed in the parent file as well.
    for im in bpy.data.images:
        if im.source=='FILE' and not im.packed_file:im.pack()

def open_take(build):
    bpy.ops.wm.open_mainfile(filepath=str(street.BLEND if build else BLEND),load_ui=False)
    sc=bpy.context.scene
    if build:
        camera(sc)
        crown(sc)
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(BLEND),compress=True,relative_remap=False)
    return sc

if __name__=='__main__':
    args=sys.argv[1:]
    build=args[0]=='build'
    sc=open_take(build)
    if build:args=args[1:]
    if args:
        # Use a second, unbroken sky chart at the pole of the old dome.
        shader=painter.FRAG.replace('out vec4 colour;', 'uniform float frame;\nout vec4 colour;')
        start=shader.index('        colour=vec4(sky,1);')
        sky=(HERE/'dome.glsl').read_text(encoding='utf8')
        painter.FRAG=shader[:start]+sky+'\n'+shader[start:]
        painter.render(sc,DIR,args)
