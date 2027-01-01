"""Blender street set and the continuous low-to-high camera move (absolute 30fps)."""
import os
from pathlib import Path
import sys
import tempfile
from math import sin, cos, pi, radians, atan2
from functools import lru_cache

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'PV/runtime'))
BASE = Path('production/02/WhiteStreet')
ART, DIR = BASE/'Art', BASE/'Drone'
WORK = DIR/'Scratch'
for folder in (WORK, DIR/'Frames', DIR/'Tests'):
    folder.mkdir(exist_ok=True, parents=True)
for key in ('TMP', 'TEMP', 'TMPDIR'):
    os.environ[key] = str(WORK)
tempfile.tempdir = str(WORK)
import bpy
from mathutils import Vector, Quaternion
import numpy as np
import cv2 as cv
from scipy.interpolate import CubicSpline, PchipInterpolator

BLEND = DIR/'WhiteStreet.blend'
BEGIN, END = 1650, 1846
rng = np.random.default_rng(275)
rand = rng.uniform
STONE = 'fffaf2'
ICE = 'eceefa'
PINK = 'f5ced8'
PALE = 'bdc9e1'
STEEL = '576995'
INDIGO = '253f79'
DARK = '23346a'
GOLD = 'c99460'
MESHES = {}
IMAGES = {0: 'Chalk', 1: 'Wayside', 2: 'Grove', 3: 'Bloom', 4: 'VaultClouds', 5: 'Blue'}

def paint():
    # Dry paint is generated in object UV space, never as a moving screen filter.
    local = np.random.default_rng(71)
    side = 1024
    y,x = np.mgrid[:side,:side].astype('f4')
    def grain(w,h):
        a = local.standard_normal((h,w)).astype('f4')
        return cv.remap(a, x*w/side, y*h/side, cv.INTER_CUBIC, borderMode=cv.BORDER_WRAP)
    v = grain(5,6)*.026 + grain(21,19)*.019 + grain(64,117)*.014 + grain(1024,1024)*.011
    for i in range(4200):
        xx,yy=local.integers(0,side,2)
        cv.line(v,(xx,yy),(xx+local.integers(2,21),yy-local.integers(1,6)),float(local.normal(0,.059)),int(local.integers(1,6)))
    v=(v*1.12+.937).clip(.65,1)
    chalk=np.stack((.36+.64*v,.076+.924*v,v*.99),axis=-1)
    cv.imwrite(str(DIR/'Chalk.png'),np.uint8(chalk*255))
    blue=cv.imread(str(ART/'Still.png'))[12:292,0:533].copy()
    blue=np.concatenate([blue,blue[:,::-1]],axis=1)
    blue=np.concatenate([blue,blue[::-1,:]],axis=0)
    cv.imwrite(str(DIR/'Blue.png'),blue)

def tex_path(key):
    return (DIR if key in (0,5) else ART)/(IMAGES[key]+'.png')

@lru_cache(None)
def rgb(key):
    return tuple((c/255)**2.2 for c in bytes.fromhex(key))+(1.,)

@lru_cache(None)
def material(key):
    m=bpy.data.materials.new(IMAGES[key])
    m['plate']=key
    m.use_nodes=True
    nt=m.node_tree
    nt.nodes.clear()
    def make(typ,x,y):
        n=nt.nodes.new('ShaderNode'+typ)
        n.location=(x,y)
        return n
    link=nt.links.new
    col=make('VertexColor',-700,-240)
    col.layer_name='Pigment'
    img=make('TexImage',-700,170)
    img.image=bpy.data.images.load(str(tex_path(key)))
    img.image.pack()
    mix=make('MixRGB',-390,20)
    mix.blend_type='MULTIPLY'
    mix.inputs[0].default_value=1
    link(col.outputs[0],mix.inputs[1]); link(img.outputs[0],mix.inputs[2])
    em=make('Emission',-40,30)
    link(mix.outputs[0],em.inputs[0])
    em.inputs[1].default_value=1.0 if key==4 else .52
    shader=em.outputs[0]
    if key!=4:
        d=make('BsdfDiffuse',-55,230)
        link(mix.outputs[0],d.inputs[0])
        add=make('AddShader',177,90)
        link(em.outputs[0],add.inputs[0]); link(d.outputs[0],add.inputs[1])
        shader=add.outputs[0]
    if key in (1,2,3):
        t=make('BsdfTransparent',150,-210)
        comb=make('MixShader',410,60)
        link(img.outputs[1],comb.inputs[0]);link(t.outputs[0],comb.inputs[1]);link(shader,comb.inputs[2])
        shader=comb.outputs[0]
    out=make('OutputMaterial',654,61)
    link(shader,out.inputs[0])
    return m

class Part:
    """Meshes are grouped by physical object and paint type for editing in Blender."""
    def __init__(self,name,mat):
        self.name=name
        self.mat=mat
        self.points=[]
        self.uv=[]
        self.paint=[]
    def quad(self,pts,tint,uv):
        self.points.extend(pts)
        self.uv.extend(uv)
        self.paint.extend([rgb(tint)]*4)
    def link(self,scene):
        me=bpy.data.meshes.new(self.name)
        n=len(self.points)
        me.vertices.add(n)
        me.vertices.foreach_set('co',np.array(self.points,'f4').ravel())
        me.loops.add(n)
        me.loops.foreach_set('vertex_index',np.arange(n,dtype='i4'))
        me.polygons.add(n//4)
        me.polygons.foreach_set('loop_start',np.arange(0,n,4,dtype='i4'))
        me.update()
        me.uv_layers.new().data.foreach_set('uv',np.array(self.uv,'f4').ravel())
        me.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT').data.foreach_set('color',np.array(self.paint,'f4').ravel())
        me.materials.append(material(self.mat))
        ob=bpy.data.objects.new(self.name,me)
        label=self.name.split(' | ')[0]
        coll=bpy.data.collections.get(label)
        if coll is None:
            coll=bpy.data.collections.new(label)
            scene.collection.children.link(coll)
        coll.objects.link(ob)

unit=((0,0),(1,0),(1,1),(0,1))
def quad(g,points,c,mat=0,uv=unit):
    key=(g,mat)
    if key not in MESHES:MESHES[key]=Part(*key)
    MESHES[key].quad(points,c,uv)

def block(g,x,y,z,w,d,h,c=STONE,m=0):
    xa,xb=x-w*.5,x+w*.5
    ya,yb=y-d*.5,y+d*.5
    ring=[(xa,ya),(xb,ya),(xb,yb),(xa,yb)]
    loft(g,[(a,b,z) for a,b in ring],[(a,b,z+h) for a,b in ring],c,m)

def loft(g,a,b,c,m=0):
    quad(g,a[::-1],c,m)
    quad(g,b,c,m)
    for i in range(4):quad(g,[a[i-1],a[i],b[i],b[i-1]],c,m)

Z=Vector((0,0,1))
def beam(g,a,b,r,c,thick=None,m=0):
    p,q=Vector(a),Vector(b)
    t=(q-p).normalized()
    u=t.cross(Z if abs(t.z)<.97 else Vector((0,1,0))).normalized()
    v=t.cross(u)*(thick or r)*.5
    u*=r*.5
    sides=[-u-v,u-v,u+v,v-u]
    loft(g,[p+i for i in sides],[q+i for i in sides],c,m)

def path(g,pts,r,c,thick=None):
    for a,b in zip(pts,pts[1:]):
        beam(g,a,b,r,c,thick)

def card(g,p,w,h,ang,key,tint='ffffff',lean=0.,rev=False):
    x,y,z=p
    a,b=w*cos(ang)*.5,w*sin(ang)*.5
    dx,dy=-lean*sin(ang),lean*cos(ang)
    corners=[(x-a,y-b,z),(x+a,y+b,z),(x+a+dx,y+b+dy,z+h),(x-a+dx,y-b+dy,z+h)]
    u=1 if rev else 0
    uv=((u,0),(1-u,0),(1-u,1),(u,1))
    if key==3:
        uv=((.47,.215),(.718,.215),(.718,.68),(.47,.68))
    quad(g,corners,tint,key,uv)

def vine(g,p,sz,angle=0,colour='ffffff'):
    card(g,p,sz,sz*.57,angle,1,colour,sz*.079,bool(rng.integers(2)))

def rise(g,x,y,z,w,d,h,taper,c=ICE,shear=0):
    def cross(t,b):
        return [(x+dx*w*t/2+shear*b,y+dy*d*t/2,z+h*b) for dx,dy in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    loft(g,cross(1,0),cross(taper,1),c)

def fly(sc):
    data=bpy.data.cameras.new('White Street | 27mm')
    camera=bpy.data.objects.new('Camera | the seat to the sky',data)
    data.clip_start=.022
    data.clip_end=1800
    data.sensor_width=36.
    sc.collection.objects.link(camera)
    sc.camera=camera
    # Absolute frame, X,Y,Z; heading off +Y, pitch, roll, focal length.
    keys=np.array([
        [1649, .81,-3.95,1.01, 23, -5, -3.4,28],
        [1661, .68,-2.52,.94, 17,-3,-2,27],
        [1679,-.02,.12,.87, 5.3,2,1.1,25.5],
        [1694,-1.05,3.89,1.16,-2,4.3,3.4,24],
        [1713,-1.64,10.67,1.66,-1.7,1.3,1.4,23],
        [1730,-1.00,17.56,1.02,4.9,-2.8,-3,24],
        [1746,.26,24.03,.64,5.4,-.7,-4,24],
        [1755,.92,27.75,1.04,2.9,5,-3.6,23.7],
        [1766,1.18,32.58,2.89,-2.2,14.8,-1.4,23.7],
        [1775,1.04,36.2,5.83,-6.3,25.6,1.8,24],
        [1789,.23,40.3,11.3,-8.1,40.2,3.6,25],
        [1804,-.87,44.68,16.3,-5.8,54.9,.9,26.5],
        [1817,-1.34,49.8,20.7,-2.73,60.7,-1.6,27.2],
        [1830,-.85,55.,24.8,-.28,62.,-.8,28.1],
        [1847,-.55,58.3,27.1,.48,62.7,-.05,28.6]])
    calc=CubicSpline(keys[:,0],keys[:,1:])
    camera.rotation_mode='QUATERNION'
    for f in range(BEGIN-1,END+2):
        x,y,z,yaw,pitch,bank,lens=map(float,calc(f))
        camera.location=x,y,z
        q=Quaternion((0,0,1),-radians(yaw))@Quaternion((1,0,0),radians(90+pitch))@Quaternion((0,0,1),radians(bank))
        camera.rotation_quaternion=q
        data.lens=lens
        camera.keyframe_insert('location',frame=f)
        camera.keyframe_insert('rotation_quaternion',frame=f)
        data.keyframe_insert('lens',frame=f)
    for f,n in [(1650,'The empty seat'),(1682,'Clear the columns'),(1703,'Over the rails'),(1728,'Underpass'),(1749,'The petal lifts'),(1774,'Beyond the vault'),(1797,'Upwind')]:
        sc.timeline_markers.new(n,frame=f)

def station():
    g='01 Stop | Enamel seat'
    x,y=3.64,-.59
    for i in range(5):
        block(g,x+.107*i,y,.46,.094,2.34,.051,'ffffff',5)
        block(g,x+.107*i-.039,y,.512,.008,2.34,.003,'8392c7')
    for i in range(4):
        block(g,x+.515+.026*i,y,.586+i*.125,.054,2.34,.109,'ffffff',5)
        block(g,x+.515+.026*i,y,.691+i*.125,.056,2.34,.009,PALE)
    for side in (-1,1):
        b=y+side*.922
        block(g,x+.237,b,.4,.646,.078,.065,STEEL)
        for j in (-1,1):
            ax=x+.22+.296*j
            path(g,[(ax-j*.125*sin(t),b,.043+.37*t/(pi/2)) for t in np.linspace(0,pi/2,8)],.054,INDIGO,.067)
            block(g,ax,b,.014,.115,.113,.057,STEEL)
        beam(g,(x+.41,b,.32),(x+.605,b,1.023),.04,INDIGO)
        path(g,[(x+.239+.353*cos(t),b,.53+.233*sin(t)) for t in np.linspace(0,pi,17)],.044,STEEL)
        for i in range(5):
            block(g,x+.107*i,b,.512,.018,.018,.005,PALE)
    card('01 Stop | Passenger',(x+.159,y-.025,.503),.226,.263,-.97,3)
    g='01 Stop | Pergola'
    for ay in [-2.1,.94,3.98,7.02]:
        block(g,4.56,ay,.0,.158,.168,3.37)
        block(g,4.56,ay,.0,.291,.291,.221,PALE)
        path(g,[(4.58-2.86*(1.-cos(t)),ay,1.64+1.643*sin(t)) for t in np.linspace(0,pi/2,19)],.077,STONE,.111)
        beam(g,(1.72,ay,3.28),(4.98,ay,3.26),.077,PALE,.048)
        for ad in (-1.,1.):
            if (ay<0 and ad<0) or (ay>6 and ad>0):continue
            path(g,[(4.54,ay+ad*1.535*(1.-cos(t)),2.04+1.228*sin(t)) for t in np.linspace(0,pi/2,14)],.063,STONE,.09)
    block(g,3.39,2.45,3.292,3.46,9.99,.105)
    for xx in (1.68,4.99):
        block(g,xx,2.45,3.374,.1,10,.071,PALE)
        for yy in np.arange(-2.47,7.1,.42):
            vine('01 Stop | Fountain of blooms',(xx+rand(-.24,.19),yy,3.23),rand(.52,1.38),rand(-1.99,-.59),'fff0ed')
            if rng.random()<.61:
                card('01 Stop | Hanging roses',(xx-.09,yy,3.54),rand(.42,.75),-rand(.51,1.43),rand(-2.1,-.73),2,'f7f7a5')
    block('01 Stop | Stone wall',5.27,2.05,0,.31,12,.85)
    block('01 Stop | Stone wall',5.27,2.05,.85,.41,12,.054,PALE)

def paving():
    g='02 Way | Porcelain'
    block('02 Way | Underlay',0,55,-.28,27,130,.23,'858aaf')
    palette=['fffbf7','fafaff','fff6eb','fffdf6','fffcf5','f3f3ff','fbf6ff','fff9fa']
    for k in range(-6,78):
        for j in range(-5,6):
            x,y=j*1.77,1.64*k+(j%2)*.286
            block(g,x,y,-.069,1.764,1.635,rand(.063,.071),palette[int(rng.integers(len(palette)))])
    for side in [-1,1]:
        x=-.58+side*.693
        block('02 Way | Lifeline',x,49,-.004,.046,120,.01,'9d919d')
        block('02 Way | Lifeline',x+.026,49,-.004,.014,120,.012,'e6b382')
        for j in range(18):
            yy=7*j-4
            block('02 Way | Lifeline',x,yy,.007,.093,.38,.007,PALE)
            for n in range(2):
                block('02 Way | Lifeline',x,yy+.09*n,.014,.094,.021,.003,'ec927f')
    g='02 Way | Meadows'
    for i in range(650):
        y=rand(-6,92)
        x=1.69*sin(.303*y-1.136)-.63+.32*sin(y*1.1)+rand(-.355,.355)
        # A path winds through the tall grass, low enough for the camera to skim.
        q=.63+.27*sin(.53*y)+.36*sin(.72*y+.25)
        if rng.random()<.53:x+=rand(-1.1,1.1)
        if 0<y<6 and x>1.15:x-=1.26
        sz=rand(.32,1.41)*max(.55,q)
        if 19<y<28 and abs(x)<1.65:sz=min(.73,sz)
        vine(g,(x,y,-.09*sz),sz,rand(-1.38,1.38),rng.choice(['fffefa','faefff','f7ffe7','ffe7ee','fff2cc']))
    for s in (-1,1):
        for i in range(502):
            y=rand(-6,92)
            x=rand(3.95,6.3) if y>7 or s<0 else rand(4.2,5.85)
            sz=rand(.6,2.4)
            if i%6==0 and y>3:
                x-=rand(1,2.27)
                sz*=.56
            if s==1 and -2.16<y<.95 and x<5.12:
                x=5.41
                sz*=.59
            vine(g,(s*x,y,-.096*sz),sz,rand(-pi/2,pi/2))
    for i in range(1410):
        y=rand(-3,65)
        x=rand(-6,6)
        sz=rand(.012,.063)
        a=rand(0,2*pi)
        dx,dy=sz*cos(a),sz*sin(a)
        c=rng.choice(['efadc4','f9d673','fcd8de','a6b276'])
        quad('02 Way | Fallen petals',[(x-dx,y-dy,.012),(x+.55*dy,y-.55*dx,.013),(x+dx,y+dy,.014),(x-.55*dy,y+.55*dx,.016)],c)

def tree(x,y,z,scale):
    g='04 Garden | Birch %03d'%int(y*2)
    V=lambda a,b,c:(x+a*scale,y+b*scale,z+c*scale)
    lean=rand(-.51,.51)
    brush=np.random.default_rng(int((y+134)*.41*1021))
    R=brush.uniform
    def shoot(a,b,r,k=4):
        a,b=Vector(a),Vector(b)
        begin=a
        w=(b-a).length
        for j in range(1,k+1):
            dest=a.lerp(b,j/k)
            if j<k:dest+=w*Vector(R(-.047,.047,3))
            beam(g,begin,dest,scale*r*(1.-.51*j/k),brush.choice(['877087','776880','746b85','877680']))
            begin=dest
        return b
    trunk=[V(0,0,0),V(lean*.48,.1,1.29), V(1.2*lean,.17,2.48),V(.52*lean,.27,3.27),V(lean,.21,4.42)]
    for i in range(4):
        shoot(trunk[i],trunk[i+1],.255-.043*i)
    for i in range(7):
        a=i*.91
        shoot(trunk[0],V(.44*cos(a),.44*sin(a),.018),.1,3)
        card(g,V(.24*cos(a),.24*sin(a),.21*i),.61,.84,a+.73,2,'fffba9',-.15)
    for i in range(11):
        angle=i*2.408
        rad=(1.89-.116*i)*rand(.8,1.39)
        h=rand(2.48,3.46)+i*.21
        base=trunk[1+i//5]
        a,b=rad*cos(angle),rad*sin(angle)
        tip=V(a,b,h)
        mid=shoot(base,V(a*.69+lean*.44,b*.55,h-.641),.081)
        shoot(mid,tip,.053)
        for j in range(4):
            twig=mid.lerp(Vector(tip),R(-.37,.78))
            end=shoot(twig,twig+scale*Vector((R(-.68,.64),R(-.67,.61),R(.12,.87))),.028,3)
            card(g,end-Z*.23*scale,scale*R(.63,1.24),scale*R(.48,.97),R(-2,2),2,'ffffb0',R(-.28,.19))
        tint=rng.choice(['ffffcc','ecfff4','ffe69d','fffce7'])
        for r in (0,1.59):
            card(g,Vector(tip)-Z*.43*scale,scale*rand(2.26,3.31),scale*rand(1.25,1.99),angle+r,2,tint,rand(-.62,.61),r>0)
        for j in range(3):
            card(g,V(a+rand(-1,1),b+rand(-.65,.65),h+rand(-.47,.61)),scale*rand(1,1.9),scale*rand(.84,1.52),rand(-2,2),2,tint,rand(-.25,.91))

def portal(name,pos,u,v,width,depth,height,rise_z,thickness,c=STONE):
    # A sculpted, open arch: the intrados, spandrels and cap share a single span.
    p=Vector(pos)
    def section(t):
        along=u*width*.5*sin(t)
        lower=height-thickness-rise_z*(1.-cos(t))
        return [p+along+d*v*depth*.5+Z*h for d,h in [(-1,lower),(1,lower),(1,height),(-1,height)]]
    old=section(-pi/2)
    for t in np.linspace(-pi/2,pi/2,25)[1:]:
        nxt=section(t)
        for j in range(4):
            quad(name,[old[j-1],nxt[j-1],nxt[j],old[j]],c)
        old=nxt
    for side in (-1.,1.):
        a=p+side*u*(width*.5-.265)
        b=a+Z*(height-thickness-.37*rise_z)
        beam(name,a,b,.61,c)
        beam(name,a+.04*Z,a+.37*Z,.795,PALE)
        beam(name,b-Z*.35,b-Z*.28,.85,'dcc0ab')

X=Vector((1,0,0))
Y=Vector((0,1,0))
def district():
    for side in [-1,1]:
        for j in range(0,14):
            y=j*7.6
            g=('03 West' if side<0 else '03 East')+' | Court %02d'%j
            x=(6.61+(2.65 if j==0 and side>0 else 0)+1.07*cos(.73*j))*side
            high=rand(5.6,11.02) if j<6 else rand(6.,17.)
            portal(g,(x,y,0),Y,-X,7.6,.787,5.22,2.54,.465)
            block(g,x+side*3.72,y,0,4,7.55,high,ICE)
            block(g,x+side*1.52,y,4.97,4.66,7.55,.326,STONE)
            block(g,x+side*1.52,y,5.254,4.87,7.57,.049,PALE)
            for k in range(5):
                yy=y+(k-2)*1.39
                block(g,x+side*1.62,yy,.064,.258,1.256,3.79,INDIGO if k%2 else STEEL)
                block(g,x+side*1.37,yy-0.616,0,.327,.117,4.32,STONE)
                block(g,x+side*1.47,yy,2.94,.257,1.29,.068,GOLD)
                block(g,x+side*1.455,yy,0,.093,.051,3.78,PALE)
                block(g,x+side*1.44,yy,.21,.14,1.31,.26,PALE)
                block(g,x+side*1.5,yy,.004,.377,1.39,.145,STONE)
                block(g,x+side*1.442,yy,3.12,.18,1.34,.037,ICE)
                for m in (-1,1):
                    block(g,x+side*1.451,yy+.349*m,2.95,.09,.033,.86,PALE)
                for i in range(max(0,int((high-5)/2.86))):
                    block(g,x+side*1.575,yy,5.63+i*2.86,.333,.88,2.023,rng.choice([PALE,'8896bf','7b8fc0']))
                    block(g,x+side*1.4,yy,5.57+i*2.86,.167,1.07,.11,STONE)
            for top in (5.36,high+.051):
                edge=x+side*(1.57 if top>5.4 else -.59)
                block(g,edge,y,top,.39,7.6,.178,STONE)
                block(g,edge,y,top+.66,.056,7.59,.054,PALE)
                for n in range(12):
                    yy=y-3.695+n*.635
                    block(g,edge,yy,top,.047,.044,.66,STEEL)
                    if rng.random()<.78:
                        vine(g,(edge,yy,top),rand(.64,2.09),rand(.4,2.7),'fff0df')
                        if rng.random()<.44:card(g,(edge-.19*side,yy,top+.23),rand(.51,1.66),-rand(.4,3.2),1.228,2,'fcffc3',.35*side)
            if j%3==2:
                tree(x+side*2,y,high,1.2)
        for yy in ([1.,11.,20.7,33.,46.,57.,68.] if side<0 else [9.2,22.4,29.3,40.5,55.,67.]):
            tree(side*rand(4.12,5.25),yy,0,rand(.84,1.41))
        for y in (5.6,14.3,23.6,32.,46.7,56.5,66):
            x=3.81*side
            if side>0 and y==5.6:continue
            g='05 Furniture | Lamps'
            block(g,x,y,0,.084,.081,3.4,STEEL)
            block(g,x-.044*side,y,.0,.008,.025,3.4,'aaaee6')
            block(g,x,y,.16,.161,.166,.28,ICE)
            block(g,x,y,.44,.133,.121,.069,GOLD)
            beam(g,(x,y,3.0),(x-.47*side,y,3.56),.037,PALE)
            block(g,x,y,0,.196,.185,.26,PALE)
            block(g,x,y,2.53,.144,.111,.271,'de6972')
            beam(g,(x,y,3.3),(x-.67*side,y,3.72),.087,STEEL)
            block(g,x-.73*side,y,3.69,.65,.195,.07,STEEL)
            block(g,x-.73*side,y,3.58,.54,.16,.123,'fff0ad')

def crossing(y,z,slant,width,depth,height):
    g='06 Causeway | Arches %03d'%int(y)
    u=Vector((cos(slant),sin(slant),0))
    v=Vector((-sin(slant),cos(slant),0))
    centre=Vector((0,y,0))
    for i in (-1,0,1):
        p=centre+i*width*u
        portal(g,p,u,v,width,depth,z,height,.72)
        for side in (-1,1):
            a=p+v*side*(depth*.5-.127)+Z*z
            beam(g,a-u*width/2,a+u*width/2,.21,STONE)
            for k in (.41,1.01):
                beam(g,a-u*width/2+Z*k,a+u*width/2+Z*k,.055,STEEL)
            for k in range(14):
                b=a+u*width*(k/14.-.5)
                beam(g,b,b+Z*1.03,.065,PALE)
                if i==0 or k%2==0:
                    vine(g,b-Vector((0,0,.14)),rand(.77,2.74),slant+.27)
                    if rng.random()<.47:
                        card(g,b+.21*side*v+.21*Z,rand(.41,1.53),-rand(.5,2.07),slant,2,'e7ffa3',-.181)
    for x in (-.35,.35):
        beam(g,centre-u*width*1.37+v*x-Z*.79+Z*z,centre+u*width*1.37+v*x-Z*.79+Z*z,.102,PALE)

def spire(x,y,h,s):
    g='07 Meridian | Needle %d'%int(x)
    def section(z,u,w,d):
        return [Vector((x+s*u+a*w*.5,y+b*d*.5,z*h)) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    def blade(knots,col):
        for a,b in zip(knots,knots[1:]):
            loft(g,section(*a),section(*b),col)
    blade([(0,1.43,6.2,7.2),(.31,.27,3.48,4.41),(.65,0,1.45,2.51),(.79,.47,1.25,2.22),(.92,1.28,.69,1.43),(1,.42,.125,.3)],STONE)
    blade([(.42,0,2.46,3.02),(.69,-.52,.78,1.95),(.88,-.82,.43,1.31),(.98,-.22,.093,.22)],'fff7ed')
    blade([(0,-1.13,1.67,7.52),(.25,-.74,.6,5.62),(.64,-.51,.32,2.82),(.72,-.53,.16,2.06)],STEEL)
    for t in (0,1):
        a=y-2.73 if t else y+2.73
        beam(g,(x-1.36*s,a,6),(x-.35*s,y+(1.42 if not t else -1.42),h*.65),.167,ICE)
        for u in (.41,.66):
            z=h*u
            r=1.95 if u<.5 else 1.14
            arc=[(x+cos(t)*r,y+sin(t)*r*1.31,z+.27*sin(t)) for t in np.linspace(0,2*pi,36)]
            path(g,arc,.147,GOLD if u>.5 else PALE)
    for a in np.arange(0,2*pi,.67):
        p=Vector((x+2.24*cos(a),y+3.21*sin(a),h*.28))
        for j in range(3):
            card('07 Meridian | Reclaimed',p+j*.186*X,rand(2,3),-rand(2,7),a+1.2,2,'eeeeae',-.42)
    for dz in (1.,2.83):
        yy=y+2.1
        path('07 Meridian | Catenary',[(x+s*t*30,yy+t*25,h*.55+dz-5.8*t+12.36*t*t) for t in np.linspace(0,1,39)],.05,PALE)
    for i in range(5):
        rise(g,x+s*(6+i*5.24),y+rand(2,10),0,4.23,6.82,rand(12,32),.148,PALE,rand(-2.,2.))

def last_spring():
    g='10 Gardens | In the cracks'
    # Dense low growth ties the separate flower tufts to the pavement.
    for i in range(2750):
        y=rand(-4,56)
        x=1.69*sin(.303*y-1.136)-.63+.32*sin(y*1.1)+rng.normal(0,.44)
        if i%2==0:x=rng.choice([-1,1])*rand(3.7,6.7)
        if 0<y<6 and x>1.15:x-=1.26
        if -1.86<y<.68 and 3.3<x<4.71:continue
        sz=rand(.28,.97)
        tint=rng.choice(['ffffcd','ffedcc','cbe4ad','efffbb','f1d5ce'])
        card(g,(x,y,.005),sz,sz*rand(.17,.4),rand(-1.5,1.5),1,tint,rand(-.41,.44)*sz)
        card(g,(x,y,.009),sz*.74,.064,rand(-2,2),2,tint,sz*.44)
    for y in (4.1,9.6,17.9,21.4,27.23,30.5,36.,44.3):
        x=1.69*sin(.303*y-1.136)-.63+.32*sin(y*1.1)
        for i in range(8):
            a=rand(.117,.253)
            card('10 Gardens | Cosmos',(x+rand(-.72,.76),y+rand(-.48,.48),.012),a*1.13,a*rand(1.19,1.68),rand(-.94,.94),3,rng.choice(['fffaf6','fff9ff','ffe4b0','efe6ff']),lean=rand(-.11,.12))
    for s in (-1,1):
        for k in range(7):
            x=(6.61+(2.65 if k==0 and s>0 else 0)+1.07*cos(.73*k))*s
            y=7.6*k
            for i in range(24):
                yy=y+rand(-3.8,3.8)
                length=rand(.41,3.61)*(1.-.4*cos(yy*2.98))
                xx=x-s*rand(.75,1.25)
                root=(xx,yy,5.61)
                for j in range(1+int(length/.29)):
                    h=rand(.42,.84)
                    shoot=(xx+.057*cos(j),yy+.07*sin(j),5.52-.275*j)
                    beam('10 Gardens | Ivy',root,shoot,.016,'839073')
                    card('10 Gardens | Ivy',shoot,h,h*.88,rand(.57,2.81),2,rng.choice(['cffaac','ffffa3','baffc9']),.082)
                    root=shoot
            for i in range(3):
                yy=y+rand(-3.5,3.5)
                vine('10 Gardens | Ivy',(x-.89*s,yy,5.37),1.93,1.46)
        # Old junction boxes and two open platform plaques, no floating graphics.
        for y in ([7.36,27.8,50.3] if s<0 else [13.35,37.1]):
            g='05 Furniture | Terminal'
            x=s*3.48
            block(g,x,y,0,.26,.17,2.86,STEEL)
            block(g,x,y,.13,.49,.35,.97,ICE)
            block(g,x,y,2.12,.61,.194,.67,STEEL)
            block(g,x,y-.107,2.19,.49,.026,.52,STONE)
            for j in range(2):
                beam(g,(x-.158,y-.128,2.44+j*.14),(x+.158,y-.128,2.33+j*.14),.042,'d17583')
            block(g,x,y-.103,1.89,.44,.096,.122,PALE)
            for z in np.arange(.17,1.07,.074):
                block(g,x,y-.185,z,.29,.016,.017,PALE)
            vine(g,(x+.19,y-.262,-.03),1.72,.65)
    for x in (3.87,4.28):
        for i in range(12):
            y=rand(-1.8,.6)
            vine('01 Stop | Beneath',(x,y,-.035),rand(.3,.71),rand(-2,2))

def horizon():
    for i in range(50):
        x=rand(-49,49)
        rise('08 Skyline | Ice',x,rand(104,162),0,rand(3,8),7,rand(13,42),rand(.11,.79),rng.choice([ICE,STONE,PALE]),x*.06)
    def sky(a,b):
        return (695*sin(a)*cos(b),695*cos(a)*cos(b),695*sin(b))
    for i in range(72):
        a=i*pi/36-pi
        for j in range(32):
            b=j*pi/54-.27
            angular=[(a,b),(a+pi/36,b),(a+pi/36,b+pi/54),(a,b+pi/54)]
            quad('09 Sky | Painted dome',[sky(x,y) for x,y in angular],'ffffff',4,[(.5+sin(x)*(.285+.219*cos(y)),max(.005,min(.999,(y+.08)/1.66))) for x,y in angular])

def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.name='White Street | 55 to 61.53 seconds'
    sc.frame_start=BEGIN
    sc.frame_end=END-1
    sc.render.fps=30
    sc.render.resolution_x,sc.render.resolution_y=1920,1080
    sc.render.resolution_percentage=100
    sc.render.filepath=str(DIR/'Tests'/'Cycles_')
    sc.render.engine='CYCLES'
    sc.cycles.samples=3
    sc.cycles.max_bounces=1
    sc.cycles.transparent_max_bounces=16
    sc.cycles.use_denoising=False
    sc.view_settings.view_transform='Standard'
    world=bpy.data.worlds.new('Frost')
    sc.world=world
    world.color=(.25,.31,.51)
    sun=bpy.data.lights.new('Late Spring',type='SUN')
    sun.energy=1.72
    sun.angle=radians(2.6)
    obj=bpy.data.objects.new('Sun',sun)
    sc.collection.objects.link(obj)
    obj.rotation_euler=Vector((-.62,.42,-1)).to_track_quat('-Z','Y').to_euler()
    paint()
    fly(sc)
    station()
    paving()
    district()
    crossing(16.8,6.45,-.32,11.5,2.55,2.8)
    crossing(31.5,10.2,.51,12.9,2.11,4.77)
    crossing(69,18.65,-.32,22.4,3.41,10.56)
    for s in [-1,1]:
        spire(7.96*s,53.7,38.,s)
    horizon()
    last_spring()
    for part in MESHES.values():
        part.link(sc)
    bpy.data.objects['09 Sky | Painted dome'].visible_shadow=False
    sc.frame_set(1703)
    bpy.context.view_layer.update()
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.clip_end=1800.
                area.spaces.active.region_3d.view_perspective='CAMERA'
                area.spaces.active.overlay.show_overlays=False
    bpy.context.preferences.filepaths.save_version=0
    dest=DIR/'NewStreet.blend'
    print('Geometry:',len(MESHES),'objects,',sum(len(o.points)//4 for o in MESHES.values()),'quads',flush=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)
    if BLEND.exists(): raise FileExistsError(BLEND)
    os.rename(dest,BLEND)

def main():
    args=sys.argv[1:]
    if args[0]=='build':
        build()
        return
    bpy.ops.wm.open_mainfile(filepath=str(BLEND),load_ui=False)
    sc=bpy.context.scene
    if args[0]=='cycles':
        sc.render.resolution_percentage=int(args[1])
        sc.cycles.samples=int(args[2])
        for n in args[3:]:
            sc.frame_set(int(n))
            sc.render.filepath=str(DIR/'Tests'/('Cycles_'+n+'.png'))
            bpy.ops.render.render(write_still=True)
    else:
        from street_gl import render
        render(sc,DIR,args)

if __name__=='__main__':
    main()
