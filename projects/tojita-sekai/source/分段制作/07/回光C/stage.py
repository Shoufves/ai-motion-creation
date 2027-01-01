"""Local bpy 4.3, loaded without any connection to an open Blender session."""
import os,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
OUT=Path("production/07/Afterimage/C")
WORK=OUT/'Work'
REV=OUT/'Review'
ART=OUT/'Art'
for key in ('TMP','TEMP','TMPDIR'):os.environ[key]=str(WORK)
sys.path.insert(0,str(ROOT/'PV/runtime'))
import bpy
import bmesh
from mathutils import Vector,Matrix
from math import sin,cos,pi,tau,sqrt,radians
from random import Random
import numpy as np
from functools import lru_cache

def scene(name,w,h,samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.name=name
    sc.render.engine='CYCLES'
    sc.cycles.samples=samples
    sc.cycles.use_adaptive_sampling=False
    sc.cycles.use_denoising=False
    sc.cycles.preview_samples=3
    sc.cycles.max_bounces=2
    sc.cycles.transparent_max_bounces=5
    sc.render.threads_mode='FIXED'
    sc.render.threads=12
    sc.render.resolution_percentage=100
    sc.render.resolution_x=w
    sc.render.resolution_y=h
    sc.render.image_settings.file_format='PNG'
    sc.render.image_settings.color_mode='RGB'
    sc.render.image_settings.compression=12
    sc.render.fps=30
    sc.view_settings.view_transform='Standard'
    sc.view_settings.look='None'
    sc.render.use_overwrite=False
    sc.render.filepath=str(WORK/(name+'_'))
    sc.world=bpy.data.worlds.new(name+' | milky air')
    sc.world.color=(.77,.88,1.)
    return sc

def group(name):
    global active
    active=bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(active)
    return active

def add(name,data=None,parent=None):
    ob=bpy.data.objects.new(name,data)
    active.objects.link(ob)
    if parent:ob.parent=parent
    return ob

def camera(name,point,aim,lens=42,shift=0,ortho=0):
    cam=add(name,bpy.data.cameras.new(name))
    cam.location=point
    cam.rotation_euler=(Vector(aim)-Vector(point)).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens
    cam.data.clip_end=800.
    cam.data.clip_start=.005
    cam.data.shift_y=shift
    if ortho:
        cam.data.type='ORTHO'
        cam.data.ortho_scale=ortho
    return cam

def make(name,points,faces,mat,smooth=False,bevel=0,parent=None):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(points,[],faces)
    mesh.update()
    o=add(name,mesh,parent)
    if mat:mesh.materials.append(mat)
    if smooth:
        for face in mesh.polygons:face.use_smooth=True
    if bevel:
        mod=o.modifiers.new('Rolled edge','BEVEL')
        mod.width=bevel
        mod.segments=3
        mod.limit_method='ANGLE'
        mod.angle_limit=.49
        mod.harden_normals=True
        o.modifiers.new('Silk normals','WEIGHTED_NORMAL')
    return o

def rod(name,path,radius,mat,parent=None,closed=False):
    data=bpy.data.curves.new(name,'CURVE')
    data.dimensions='3D'
    data.resolution_u=8
    data.bevel_depth=radius
    data.bevel_resolution=2
    s=data.splines.new('BEZIER')
    s.bezier_points.add(len(path)-1)
    for p,q in zip(s.bezier_points,path):
        p.co=q
        p.handle_left_type=p.handle_right_type='AUTO'
    s.use_cyclic_u=closed
    data.materials.append(mat)
    return add(name,data,parent)

def linear(hexval):
    return tuple(((int(hexval[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1.,)

class Nodes:
    def __init__(self,mat):
        mat.use_nodes=True
        self.tree=mat.node_tree
        self.tree.nodes.clear()
        self.y={}
    def new(self,kind,level=0):
        n=self.tree.nodes.new('ShaderNode'+kind)
        n.location=(level*245,self.y.get(level,0))
        self.y[level]=n.location.y-363
        return n
    def link(self,v,to):
        if hasattr(v,'is_output'):self.tree.links.new(v,to)
        else:to.default_value=v
    def maths(self,op,x,y,z=None,level=1):
        n=self.new('Math',level)
        n.operation=op
        self.link(x,n.inputs[0]);self.link(y,n.inputs[1])
        if z is not None:self.link(z,n.inputs[2])
        return n.outputs[0]
    def mix(self,a,b,q,level=1,kind='MIX'):
        n=self.new('MixRGB',level)
        n.blend_type=kind
        self.link(q,n.inputs[0]);self.link(a,n.inputs[1]);self.link(b,n.inputs[2])
        return n.outputs[0]
    def ramp(self,k,items,level=2):
        n=self.new('ValToRGB',level)
        self.link(k,n.inputs[0])
        r=n.color_ramp
        r.elements.remove(r.elements[1])
        for i,(pos,col) in enumerate(items):
            a=r.elements.new(pos) if i else r.elements[0]
            a.position=pos
            a.color=linear(col)
        return n.outputs[0]
    def noise(self,p,size,d=3,level=-2):
        n=self.new('TexNoise',level)
        self.link(p,n.inputs[0])
        n.inputs['Scale'].default_value=size
        n.inputs['Detail'].default_value=d
        return n.outputs['Fac']
    def emit(self,rgb,level=6):
        n=self.new('Emission',level)
        self.link(rgb,n.inputs[0])
        self.link(n.outputs[0],self.new('OutputMaterial',level+1).inputs[0])
        return n

def paint(name,colors,fog=0,ao=0,wear=1.,rim=0.):
    mat=bpy.data.materials.new(name)
    mat.diffuse_color=linear(colors[2])
    n=Nodes(mat)
    geo=n.new('NewGeometry',-5)
    vec=geo.outputs['Normal']
    base=geo.outputs['Position']
    sun=n.new('VectorMath',-4)
    sun.operation='DOT_PRODUCT'
    n.link(vec,sun.inputs[0])
    n.link((.812,.139,.566),sun.inputs[1])
    dot=sun.outputs['Value']
    large=n.noise(base,8.1,3,-3)
    fine=n.noise(base,168.,1.8,-3)
    noise=n.maths('MULTIPLY_ADD',large,.72,n.maths('MULTIPLY',fine,.28,level=-2),-1)
    grain=n.maths('MULTIPLY_ADD',noise,.44*wear,.508-.22*wear,0)
    fac=n.maths('MULTIPLY_ADD',dot,.452,grain,1)
    # Dry-brush facets. Broad optical lighting is held separately from pigment.
    c=n.ramp(fac,list(zip([.09,.411,.57,.791,.838,.975],colors)),2)
    if ao>=.49:
        grain1=n.noise(base,25.,3.1,-1)
        grain2=n.noise(base,82.,2.1,-1)
        brush=n.maths('MULTIPLY_ADD',grain1,.63,n.maths('MULTIPLY',grain2,.37,level=0),1)
        wear1=n.maths('MULTIPLY_ADD',brush,1.8,n.maths('MULTIPLY',dot,.158,level=0),2)
        wash=n.maths('MULTIPLY_ADD',wear1,8.3,-10.,3)
        c=n.mix(c,linear('ffefb2') if colors[2][0]>'9' else linear('a87050'),wash,4)
        reflected=n.maths('MULTIPLY_ADD',large,.85,n.maths('MULTIPLY',dot,.17,level=0),2)
        c=n.mix(c,linear('3e316d'),n.maths('MULTIPLY_ADD',reflected,-1.37,.66,3),5)
    if rim:
        f=n.new('LayerWeight',1)
        a=n.maths('POWER',f.outputs['Facing'],2.55,level=2)
        c=n.mix(c,linear('fff7cf'),n.maths('MULTIPLY',a,rim,level=3),4)
    if ao:
        o=n.new('AmbientOcclusion',2)
        o.samples=3;o.inputs['Distance'].default_value=.105
        a=n.maths('MULTIPLY_ADD',o.outputs['AO'],ao,1.-ao,level=3)
        c=n.mix(linear(colors[0]),c,a,5)
    if fog:
        z=n.new('CameraData',2).outputs['View Distance']
        a=n.maths('MULTIPLY_ADD',z,fog,-2.6*fog,3)
        a=n.maths('MINIMUM',a,.954,level=4)
        c=n.mix(c,linear('f9f1f6'),a,6)
    n.emit(c,8)
    return mat

def save(path):
    assert not path.exists(),path
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(path),relative_remap=False,compress=True)

def snap(sc,cam,file,w,h,scale=100):
    assert not file.exists(),file
    sc.camera=cam
    sc.render.resolution_x=w;sc.render.resolution_y=h
    sc.render.resolution_percentage=scale
    sc.render.filepath=str(file)
    print('Camera:',cam.name,'->',file,flush=True)
    bpy.ops.render.render(write_still=True)
