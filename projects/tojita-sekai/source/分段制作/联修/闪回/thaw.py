"""Localized Cycles negative: the water travels down and off the melting ledge."""
from pathlib import Path
import sys, os, math
from math import sin, cos, pi

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PROD=Path('production')
OUT=PROD/'Refine08/Memories'
FROST=OUT/'Rain'
WORK=OUT/'Work'
for folder in (WORK, FROST):
    folder.mkdir(parents=True,exist_ok=True)
for name in ('TMP','TEMP','TMPDIR'):
    os.environ[name]=str(WORK)
sys.path[:0]=[str(ROOT/'PV/runtime')]
import bpy
from mathutils import Vector
from math import tau
import numpy as np

V=.006
def p(x,y,z):
    return Vector((x*V,-y*V,z*V))

def ease(a,b,t):
    u=min(1.,max(0.,(t-a)/(b-a)))
    return u*u*(3.-2.*u)

def sculpt(scene):
    # The wind in the cannon set runs screen-right, lifting the loose snow.
    # Start in the broken snowpack, thread a bead along the lip, then break.
    old=bpy.data.objects['Drop | volume held by its lip']
    glass=old.active_material
    # A windward snowbank and a flat of blue enamel are outside the frame.
    # The dark side of the lens is the far lip, not an inked circumference.
    for name,factor in [('Sun on a snowdrift',8.),('Far ridge',.14),
                        ('Cornice',2.2),('Sun on the upper lip',2.8)]:
        mat=bpy.data.materials['Source | '+name]
        emit=next(n for n in mat.node_tree.nodes if n.type=='EMISSION')
        emit.inputs['Strength'].default_value*=factor
    for name,col in [('Trunnion plate',(.46,.52,.66,1.)),('Melt lip',(.61,.66,.77,1.)),
                     ('Muzzle | outer sleeve',(.75,.78,.92,1.))]:
        o=bpy.data.objects.get(name)
        if o is None:continue
        mat=o.active_material.copy()
        mat.name='Under the melt | '+name
        o.active_material=mat
        node=mat.node_tree.nodes
        em=next(n for n in node if n.type=='EMISSION')
        path=em.inputs[0].links[0].from_socket
        mult=node.new('ShaderNodeMixRGB')
        mult.blend_type='MULTIPLY'
        mult.inputs[0].default_value=1.
        mult.inputs[2].default_value=col
        mat.node_tree.links.new(path,mult.inputs[1])
        mat.node_tree.links.new(mult.outputs[0],em.inputs[0])
    old.hide_render=True
    old.hide_viewport=True
    neck=bpy.data.objects['Drop | meniscus']
    neck.hide_render=True
    neck.hide_viewport=True
    for ob in bpy.data.collections['16 | Runoff from the upper lip'].objects:
        if ob.type!='MESH':
            continue
        # Losing the sunlit edge of that overhang exposes a dark wet notch.
        basis=ob.shape_key_add(name='Snow on the rim')
        end=ob.shape_key_add(name='Dissolving')
        for src,dst in zip(basis.data,end.data):
            x,y,z=src.co/V
            t=-y
            blade=ease(320.,385.,t)
            strength=math.exp(-.5*((x-697.)/12.)**2)
            dst.co=p(x+.74*strength-1.7*blade, t+strength*(4.1-7.9*blade)-4.4*blade,z-2.9*strength)
        for f,k in ((9399,0.),(9409,.41),(9413,.47),(9424,.9),(9431,1.)):
            end.value=k
            end.keyframe_insert('value',frame=f)
    for ob in bpy.data.collections['16 | Runoff from the upper lip'].objects:
        if ob.type=='CURVE':
            ob.hide_render=True
    body=bpy.data.collections.new('18 | Runnel, capillary neck and crosswind')
    scene.collection.children.link(body)
    samples,steps=24,32
    def surface(name,shape):
        faces=[]
        for j in range(steps):
            for k in range(samples):
                i=j*samples+k
                v=j*samples+(k+1)%samples
                faces.append((i,v,v+samples,i+samples))
        def mesh(f):
            vertices=[]
            for j in range(steps+1):
                u=j/steps
                x,y,z,r=shape(f,u)
                for i in range(samples):
                    a=tau*i/samples
                    vertices.append(p(x+r*cos(a),y,z+r*sin(a)))
            return vertices
        data=bpy.data.meshes.new(name)
        data.from_pydata(mesh(9399),[],faces)
        data.update()
        for face in data.polygons:
            face.use_smooth=True
        obj=bpy.data.objects.new(name,data)
        body.objects.link(obj)
        data.materials.append(glass)
        obj.shape_key_add(name='From snow')
        for f in range(9400,9432):
            key=obj.shape_key_add(name='Flow '+str(f))
            key.data.foreach_set('co',np.asarray(mesh(f),dtype='f').ravel())
            for d in (-1,0,1):
                key.value=float(d==0)
                key.keyframe_insert('value',frame=f+d)
        mod=obj.modifiers.new('Surface tension','SUBSURF')
        mod.levels=1
        mod.render_levels=1
    def bead(f,u):
        t=f-9399
        growth=ease(-2.,17.,t)
        stretch=ease(14.,20.,t)
        detach=ease(19.,21.,t)
        a=max(0,t-20)
        settle=ease(21.,25.,t)
        body=sin(pi*u)**(.7-.18*detach)
        w=(3.2+5.55*growth-.8*stretch+.65*detach+.033*a)
        rad=w*body*(1.-(.56*(1.-detach)+.06)*cos(pi*u))
        h=4.5+5.2*growth+6.7*stretch-6.9*detach+.75*sin(1.4*a)
        y=381.3-3.65*growth+2.*u*h+13.*detach+.313*a*a+.89*a
        x=705.1-1.05*growth+(.45+1.01*stretch+.38*sin(.64*t))*u+(.108*a*a+.74*a)+(u-.5)*(-1.42*settle)
        return x,y,71.+.74*growth+.43*a,rad
    def film(f,u):
        t=f-9399
        q=316.+61.*ease(-1,16,t)
        v=319.+63.*u-3.45*ease(10,28,t)*u
        surge=math.exp(-.5*((v-q)/5.2)**2)
        x=697.+6.*u+.41*sin(2*tau*u)+.7*ease(10,25,t)
        return x,v,76.6-3.22*u,.32+2.22*surge+.28*ease(v,v+5,q)
    def thread(f,u):
        t=f-9399
        contract=ease(19,21,t)
        stretch=ease(16,20,t)
        h=6.+5.4*stretch-8.4*contract
        x=704.23+.59*u+.71*stretch*u
        return x,374.1+h*u,72.,(.96-.84*stretch+.96*contract)*(.9+.42*abs(2.*u-1.))
    surface('01 | Meltwater following the furrow',film)
    surface('02 | Contracting filament',thread)
    surface('03 | Wind borne drop',bead)
    for ob in [*body.objects,*bpy.data.collections['16 | Runoff from the upper lip'].objects]:
        ob.location.x-=7.*V
    scene.name='Thaw | the last snow'
    scene.render.threads_mode='FIXED'
    scene.render.threads=5
    scene.render.use_persistent_data=True
    scene.cycles.samples=84
    scene.cycles.adaptive_min_samples=6
    scene.cycles.adaptive_threshold=.024
    r=scene.render
    r.border_min_x=248/1920.;r.border_max_x=440/1920.
    r.border_min_y=330/1080.;r.border_max_y=704/1080.
    r.filepath=str(FROST/'####.png')
    scene.frame_set(9399)

if __name__=='__main__':
    target=OUT/'Rain.blend'
    if not target.exists():
        bpy.ops.wm.open_mainfile(filepath=str(PROD/'07/Afterimage/C/Dewglass.blend'),load_ui=False)
        sculpt(bpy.context.scene)
        bpy.context.preferences.filepaths.save_version=0
        bpy.ops.wm.save_as_mainfile(filepath=str(target),relative_remap=True,compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(target),load_ui=False)
    sc=bpy.context.scene
    for f in list(map(int,sys.argv[1:])) or range(9399,9432):
        assert 9399<=f<9432
        path=FROST/f'{f}.png'
        if path.exists():
            continue
        sc.frame_set(f)
        sc.render.filepath=str(path)
        bpy.ops.render.render(write_still=True)
        assert path.exists()

