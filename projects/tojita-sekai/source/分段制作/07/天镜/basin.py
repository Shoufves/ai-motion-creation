"""The lake is the survey datum. +Y north, all structures have physical relief."""
import os,sys,math,random
from math import sin,cos,pi,sqrt,atan2,hypot
from pathlib import Path
import numpy as np
BASE=Path(__file__).resolve().parents[3]
DIR=Path('production/07/Parallax')
for key in ('TEMP','TMP','TMPDIR'):os.environ[key]=str(DIR/'Work')
sys.path.insert(0,str(BASE/'PV/runtime'))
import bpy
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.temporary_directory=str(DIR/'Work')
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=3
sc.cycles.use_denoising=False
sc.cycles.max_bounces=0
sc.cycles.use_adaptive_sampling=False
sc.render.threads_mode='FIXED'
sc.render.threads=10
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.view_settings.view_transform='Standard'
sc.world=bpy.data.worlds.new('Porcelain daylight')
sc.world.use_nodes=True
sky=sc.world.node_tree.nodes['Background']
sky.inputs['Strength'].default_value=1
sky.inputs['Color'].default_value=(.146,.25,.59,1)
sun=bpy.data.lights.new('Across the locks','SUN')
sun.energy=3.82
sun.angle=.036
sun.color=(1,.949,.887)
so=bpy.data.objects.new(sun.name,sun)
sc.collection.objects.link(so)
so.rotation_euler=Vector((.85,-.56,-1)).to_track_quat('-Z','Y').to_euler()
ca=bpy.data.cameras.new('True Nadir')
cam=bpy.data.objects.new(ca.name,ca)
sc.collection.objects.link(cam)
cam.location=(0,0,3840)
cam.rotation_euler=(0,0,0)
ca.type='ORTHO'
ca.clip_end=10000
sc.camera=cam
random.seed(184)
U=random.uniform
R=random.random
pick=random.choice
r=pi/180
glaze='ecf3ff f3fafa d0e2f8 b5cdea 91aed7 6489b6 3863a2 1b3882 0c2261 08194e 176591 3fb4c9 94ddd8 c8f8ef 327c87 499e8e 83c494 abd098 ed9bb0 f9c6d6 e95070 9babb7 525e94 d3dafa fff8ef 192d51 b3cfab 72a4cf 294884'.split()
mats=[]
for i,h in enumerate(glaze):
    m=bpy.data.materials.new('Fired %02d %s'%(i,h))
    col=tuple((v/255.)**2.2 for v in bytes.fromhex(h))+(1.,)
    m.diffuse_color=col
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=col
    bs.inputs['Roughness'].default_value=.94
    bs.inputs['Specular IOR Level'].default_value=.04
    mats.append(m)

V=[];P=[];M=[]
def send(name):
    mesh=bpy.data.meshes.new(name)
    mesh.from_pydata(V,[],P)
    for a in mats:mesh.materials.append(a)
    mesh.polygons.foreach_set('material_index',np.asarray(M,np.int32))
    obj=bpy.data.objects.new(name,mesh)
    sc.collection.objects.link(obj)
    print(name,len(P),flush=True)
    V.clear();P.clear();M.clear()
    return obj
def slab(pts,z,h,m,wall=None):
    j=len(V);n=len(pts)
    V.extend((x,y,z) for x,y in pts)
    P.append(tuple(range(j,j+n)));M.append(m)
    if h<=0:return
    V.extend((x,y,z-h) for x,y in pts)
    P.extend((j+i,j+n+i,j+n+(i+1)%n,j+(i+1)%n) for i in range(n))
    M.extend([m if wall is None else wall]*n)
def rect(x,y,w,d,z,h,m,a=0,wall=None):
    u,v=cos(a)*w*.5,sin(a)*w*.5
    s,t=-sin(a)*d*.5,cos(a)*d*.5
    slab(((x-u-s,y-v-t),(x+u-s,y+v-t),(x+u+s,y+v+t),(x-u+s,y-v+t)),z,h,m,wall)
def local(x,y,a,u,v):return (x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a))
def lane(x,y,a):
    def piece(u,v,w,d,z,h,m,wall=None):
        rect(*local(x,y,a,u,v),w,d,z,h,m,a,wall)
    return piece
def disk(x,y,rad,z,h,m,n=20):
    slab([(x+rad*cos(i*2*pi/n),y+rad*sin(i*2*pi/n)) for i in range(n)],z,h,m)
def line(x,y,X,Y,w,z,h,m):
    rect((x+X)*.5,(y+Y)*.5,hypot(x-X,y-Y)+.12,w,z,h,m,atan2(Y-y,X-x))
def strip(points,w,z,h,m,offset=0):
    pts=[]
    for i,(x,y) in enumerate(points):
        l=points[max(0,i-1)]
        u=points[min(i+1,len(points)-1)]
        a=atan2(u[1]-l[1],u[0]-l[0])
        pts.append([local(x,y,a,0,offset+w*.5),local(x,y,a,0,offset-w*.5)])
    j=len(V)
    for a,b in pts:V.extend([a+(z,),b+(z,),a+(z-h,),b+(z-h,)])
    for k in range(len(pts)-1):
        q=j+k*4
        P.extend([(q,q+1,q+5,q+4),(q+2,q,q+4,q+6),(q+1,q+3,q+7,q+5)])
        M.extend([m]*3)
    u=len(V)-4
    P.extend([(j+1,j,j+2,j+3),(u,u+1,u+3,u+2)]);M.extend([m,m])
def arc(rad,a,b,w,z,h,m,x=0,y=0):
    n=max(3,int((b-a)*max(1.,rad/285)))
    strip([(x+rad*cos(t),y+rad*sin(t)) for t in np.linspace(a*r,b*r,n+1)],w,z,h,m)
def bz(x0,x1,x2,x3,n=90):
    return [tuple((1.-t)**3*a+3*(1.-t)**2*t*b+3*t*t*(1.-t)*c+t**3*d for a,b,c,d in zip(x0,x1,x2,x3)) for t in np.linspace(0,1,n)]
def tree(x,y,z,k,petal=False):
    m=pick([18,18,19,19,24]) if petal else pick([14,15,16,17,16,26])
    a=U(0,6.28);j=len(V)
    for i in range(7):
        t=i*.8976+a
        V.append((x+k*cos(t)*U(.74,1.17),y+k*sin(t)*U(.74,1.22),z+k*U(.27,.81)))
    V.append((x-k*.15,y+k*.24,z+k*1.51))
    for i in range(7):
        P.append((j+i,j+(i+1)%7,j+7));M.append(m)
def park(x,y,a,w,d,z,n):
    rect(x,y,w,d,z,.6,14,a)
    for _ in range(n):
        u=U(-.5,.5);v=U(-.5,.5)
        tree(*local(x,y,a,u*w,v*d),z,U(1.5,5.8),sin(u*11+v*4)>.6)
def roof(x,y,w,d,z,h,m,a):
    f=lane(x,y,a)
    f(0,0,w,d,z,h,m,4)
    if min(w,d)<4:return
    if R()<.56:
        f(0,0,w*.92,d*.84,z+.18,.27,pick((m,m,3,23)))
        f(w*.15,d*.04,w*.38,d*.47,z+1.1,1.,pick((0,1,2)))
    else:
        f(0,0,w*.65,d*.26,z+.4,.58,pick((4,5,27)))
        if R()<.45:f(w*.32,-d*.12,2.3,2.1,z+2.35,2.4,1)
def district(x,y,a,w,d,z):
    block=lane(x,y,a)
    block(0,0,w,d,z,z+101,pick((1,2,2,3,4,21)),5)
    block(-w*.49,0,1.35,d,z+.3,.5,0)
    block(0,d*.47,w,1,z+.33,.5,0)
    if R()<.14:
        for i in (-1,1):
            block(0,d*.38*i,w*.88,d*.14,z+11,14,24)
            block(w*.395*i,0,w*.12,d*.76,z+11,14,0)
        park(x,y,a,.59*w,.5*d,z+.12,9)
        return
    if R()<.21:
        block(0,0,w*.87,d*.89,z+.2,.33,0)
        if R()<.36:park(x,y,a,.67*w,.71*d,z+.22,21)
        else:
            zt=z+U(6,37)
            roof(x,y,w*.54,d*.78,zt,zt-z,pick([0,1,23,24]),a)
            block(-.31*w,.22*d,.32*w,.37*d,zt*.71,zt,24)
            block(.285*w,-.14*d,.28*w,.58*d,zt*.83,zt,2)
        return
    for side in (-1,1):
        size=d*U(.21,.37);u=-w*.45
        while w*.45>u+4:
            t=min(w*.46-u,U(3.5,13))
            cx,cy=local(x,y,a,u+t*.5,side*(.44*d-size*.5))
            h=U(3,12)
            if R()<.73:roof(cx,cy,t-.48,size*U(.65,1.35),z+h,h,pick([0,0,1,23,24,2]),a)
            else:tree(cx,cy,z,size*.43,R()<.33)
            u+=t+U(0,1.3)
    if R()<.55:tree(x,y,z,d*.13,R()<.52)

H=445.
# The high spillway and the submerged channel have different profiles.
def gorge(x):return .64*x-315
def delta(y):return -686+.38*y+61*sin(y/215)
def land(x,y):
    if x>180 and abs(gorge(x)-y)<103:return -82
    if x<0 and abs(x-delta(y))<89:return -21
    return 22 if y>gorge(x) else 10
rect(0,0,4000,4000,-105,6,8)
zone=[(-1550,-1350),(1600,-1350),(1600,gorge(1600)-107),(235,gorge(235)-107),(235,gorge(235)+107),(1600,gorge(1600)+107),(1600,1450),(-1550,1450)]
slab(zone,3,83,4)
ch=[(delta(j),j) for j in np.linspace(-1460,1460,160)]
strip(ch,225,4,4,3)
strip(ch,192,4.5,6,10)
strip(ch,156,4.6,6,11)
strip(ch,114,4.7,6,10,7)
for side in [-1,1]:
    strip(ch,6,14,12,1,side*103)
    strip(ch,2,15,12,5,side*110)
for i in range(410):
    y=U(-920,850)
    x=delta(y)+U(-75,75)
    rect(x,y,U(.6,2),U(1,28),4.9,0,pick([11,11,11,12,4]),-atan2(delta(y+12)-delta(y-12),24))
for a,b,rad,w,m in [(180,202,423,82,11),(8,20,439,134,10),(72,118,459,33,12),(216,270,494,32,5)]:
    arc(rad,a,b,w,6,2,m)
send('Floodplain | old channel')
for edge in (-1,1):
    t=atan2(.64,1.)
    for k in range(16):
        x=320+k*86
        y=gorge(x)+edge*113
        b=lane(x,y,t)
        z=U(27,70) if edge==1 else U(15,38)
        b(0,edge*20,102.2,50,z,145,2,8)
        b(0,edge*1,101,7,z+1.5,3,0)
        b(-20,edge*26,42,16,z+3,6,pick([1,2,3]))
        b(-40,-edge*7,13,22,z-4,129,5)
        b(30,-edge*4,9,27,z-11,135,4)
        for p in (-16,17):b(p,-edge*21,8,29,-33,64,6)
    strip([(x,gorge(x)+edge*61) for x in [445,1640]],13,-44,48,6)
    strip([(x,gorge(x)+edge*29) for x in [246,1640]],12,-69,14,10)
for k in range(31):
    x=U(410,1380);b=lane(x,gorge(x),atan2(.64,1.))
    b(0,U(-46,46),U(9,64),U(7,15),-U(55,98),45,pick([7,6,10,5]))
send('East | wall and penstocks')
# Gridded settlements on individually oriented terraces. Keep the old forest strip open.
def green(x):return -.53*x-485+45*cos(x/157)
for j,(cx,cy,ang,cols,rows,wd,dd) in enumerate([
 (-973,402,-.31,19,24,46,35),(-1056,-538,.38,14,21,45,35),(-350,-555,.36,20,20,44,42),
 (-220,705,-.31,28,18,42,33),(529,637,.565,18,19,50,36),(1000,394,.565,18,17,44,32),
 (949,-375,-.36,18,28,50,40),(250,-584,.21,16,18,61,54)]):
    sy=-rows*dd*.53
    while sy<rows*dd*.56:
        rowH=dd*U(.56,1.48)
        sx=-cols*wd*.52-U(0,wd)
        while sx<cols*wd*.52:
            blockW=wd*U(.52,1.71)
            sx+=blockW
            x,y=local(cx,cy,ang,sx-.5*blockW,sy+.5*rowH)
            if hypot(x,y)<528 or abs(x)>1290 or abs(y)>1030:continue
            if x>75 and abs(gorge(x)-y)<192 or abs(x-delta(y))<131 or abs(y-green(x))<55:continue
            if (x+880)**2+(y-263)**2<124**2:continue
            if (x+591)**2+(y+240)**2<74**2:continue
            if j==0 and (y<-56 or x>-630):continue
            if j==1 and (y>=-56 or x>-720):continue
            if j==2 and (x<=-720 or x>=-125 or y>0):continue
            if j==3 and (y<0 or x>307 or x<=-630):continue
            if j==4 and (x<=307 or y<gorge(x) or x>765):continue
            if j==5 and (x<=765 or y<gorge(x)):continue
            if j==6 and (x<596 or y>=gorge(x)):continue
            if j==7 and (x>=596 or x<-125 or y>=0):continue
            z=9+7*int(sin(x*.016+y*.004)>.0)+U(.2,3.5)
            if R()<.95:district(x,y,ang,blockW-U(1.7,6),rowH-U(1.8,4.4),z)
        sy+=rowH+pick([.1,2,7])
    send('Terraces %02d'%j)
# West railway right-of-way, reclaimed by the conservatory below.
wood=[(x,green(x)) for x in np.linspace(-1500,1300,190)]
strip(wood,85,16,30,2)
strip(wood,67,17,6,16)
for i in range(3240):
    x=U(-1300,540);y=green(x)+U(-1,1)*(48+15*sin(x*.039)+9*cos(x*.085))
    if hypot(x,y)<442:continue
    tree(x,y,18,U(2,8),sin(x*.044+y*.04)>.54)
for offset in (-33,14):
    strip(wood,5,19,4,0,offset)
send('Garden promenade')
def viaduct(points,z,w):
    strip(points,w,z-2,8,5)
    strip(points,w-1,z,4,0)
    for a in [-1,1]:
        strip(points,1,z+1,1,6,w*.22*a)
        strip(points,1.15,z+1.4,1,1,w*.46*a)
    for i in range(2,len(points)-2,6):
        x,y=points[i];X,Y=points[i+1]
        b=lane(x,y,atan2(Y-y,X-x))
        b(0,0,w*.48,w*.86,z-5,z+106,5)
        b(0,0,w*.95,w*1.37,z-6,5,2)
        b(0,0,w*.92,w*1.68,z-6.5,2,0)
def span(x,y,a,w,z,length):
    b=lane(x,y,a)
    b(0,0,length,w,z,8,1)
    for side in (-1,1):
        b(0,side*w*.38,length,1.8,z+1,1.4,4)
        b(0,side*w*.49,length,2.5,z+2,2,0)
        b(side*length*.32,0,w*.51,w*1.31,z-4,z+107,3)
        b(side*length*.32,0,w*.57,w*1.41,z-2,3,0)
        b(side*length*.32,0,5,w*.68,z+.1,.7,19)
for x,a,w,z in [(542,1.83,15,70),(803,2.118,40,98),(849,2.118,11,96),(1194,1.35,29,76)]:
    span(x,gorge(x),a,w,z,610)
for y,a,w,z in [(344,.12,27,75),(-289,-.3,23,63),(-317,-.3,9,59),(157,-.31,8,43),(-654,-.12,23,48)]:
    length=302 if y==157 else (335 if y==344 else 440)
    span(delta(y),y,a,w,z,length)
    for side in [-1,1]:
        p=local(delta(y),y,a,length*.499*side,0)
        b=lane(*p,a)
        b(0,0,38,w*1.17,z-2,z,2)
        b(0,0,12,w*1.36,z+.4,5,0)
        b(0,0,4,w*1.08,z+1,6,5)
rail=bz((-1390,-390),(-799,-267),(-910,358),(-95,716),130)
fork=bz((-898,-97),(-808,313),(-572,471),(-602,1220))
viaduct(rail,94,20)
viaduct(fork,100,13)
viaduct(bz((268,-1169),(345,-456),(1262,-327),(1222,936),160),115,19)
for j in [65,66,67,68]:
    x,y=rail[j];X,Y=rail[j+1]
    b=lane(x,y,atan2(Y-y,X-x))
    b(0,0,hypot(X-x,Y-y)*.93,7.4,100,6,6)
    b(-.5,0,hypot(X-x,Y-y)*.81,6.8,101,2,1)
    if j==68:b(5,0,3,7,101.3,.7,20)
send('Transit | fork, viaduct and four cars')

# Intake towers: individually sloped petals on a shaft, with a shaded gutter.
def catchment(x,y,z,rad,n,phase):
    disk(x,y,rad*.46,28,47,5,32)
    disk(x,y,rad*.14,z,z-6,5)
    disk(x,y,rad*.67,z-11,6,4,32)
    for i in range(n):
        angle=(i+.5)*pi*2/n+phase
        p=[]
        for j in range(11):
            t=j/10
            a=angle+(t-.5)*pi*1.94/n
            d=(1-.12*(2*t-1)**2)*rad*(.92+.074*cos(i*4.55)+.105*sin(i*1.7))
            p.append((x+d*cos(a),y+d*sin(a),z+.19*rad*(1-(2*t-1)**2)))
        v=len(V)
        V.extend([(x,y,z-.24*rad)]+p)
        for j in range(10):
            P.append((v,v+j+1,v+j+2))
            M.append(([3,2,2,0,0,1,1,24,1,0][j] if i%3 else [4,3,2,2,0,0,0,1,1,0][j]))
        if i%3==0:
            for u in [.44,.63,.80]:
                arc(rad*u,angle/r-118/n,angle/r+105/n,.7,z+rad*.19*u,1,2,x,y)
    disk(x,y,rad*.156,z-4,rad*.22,0)
    disk(x,y,rad*.114,z-3,2,6)
    b=lane(x,y,phase)
    b(-.04*rad,0,.38*rad,rad*.07,z,7,1)
    b(-.14*rad,0,.032*rad,rad*.07,z+.08,.7,20)
for q in [(-924,280,110,145,14,.11),(-1030,129,81,51,9,.32),(-771,408,54,38,8,.31),
          (715,-311,89,92,12,.2),(783,-410,90,38,8,.31),(597,-259,69,37,6,.55),
          (562,529,82,78,12,.6)]:
    catchment(*q)
send('Collectors | porcelain canopies')
# Irregular parcels and quay levels; interrupted collars for the canal mouths.
disk(0,0,477,24,34,2,420)
disk(0,0,461,24.5,6,12,512)
disk(0,0,450,24.7,5,11,512)
disk(0,0,445,24.9,5,10,512)
disk(0,0,438,25,5,7,512)
for lo,hi in [(3,43),(45,105),(114,155),(162,183),(184,216),(221,272),(279,334),(336,359)]:
    arc(465,lo,hi,11,35,21,0)
    arc(454,lo,hi,4,31,12,24)
    arc(473,lo,hi,2,35,13,5)
    a=lo
    while a<hi-.1:
        b=min(a+U(1.5,6),hi)
        w=U(7,27)
        if R()<.4:
            arc(443-w*.15,a,b,w,25.4,.2,pick([10,11,11,12,27]))
        arc(481+w*.46,a,b,w,28,34,pick([0,0,1,2,3]))
        if b-a>1.8 and R()>.38:
            t=(a+b)*.5*r
            roof(495*cos(t),495*sin(t),min(32,(b-a)*6),w*.8,U(37,56),29,pick([1,2,24]),t+pi*.5)
        else:
            for j in range(5):
                t=U(a,b)*r
                tree(483*cos(t),483*sin(t),28,U(3,7),R()<.25)
        a=b+U(.07,.59)
for a,d in [(16,32),(37,10),(97,24),(131,30),(139,36),(151,18),(198,20),(203,22),(238,33),(241,33),(243,24),(333,18)]:
    b=lane(461*cos(a*r),461*sin(a*r),r*a)
    b(-d*.5,0,d+11,8,32,13,0)
    b(-d*.7,-2,d*.32,2.2,33,2,3)
    b(-d-4,0,3,13,32,5,0)
for a in (108,159,218,275,359):
    b=lane(456*cos(a*r),456*sin(a*r),r*a)
    b(34,0,115,32,29,9,10)
    b(34,0,115,23,29.4,3,11)
    for s in [-1,1]:
        b(37,s*18,123,6,38,35,0)
        b(25,s*18,24,4,44,6,19)
    b(49,0,12,61,48,5,0)
send('Basin | spillways and quays')
def poolwall():
    # Carve the deep gate out of the inner ends of both retaining walls.
    obj=bpy.data.objects['East | wall and penstocks']
    import bmesh
    bm=bmesh.new();bm.from_mesh(obj.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x<427],context='VERTS')
    bm.to_mesh(obj.data);bm.free()
poolwall()
for a in (1,2,-1,-2):
    b=lane(454,74*a,.05)
    b(0,0,41,25,39,80,4)
    b(0,0,38,16,40,8,0)
    b(-12,0,4,14,40.1,1,20)
    b(33,0,40,5,34,10,2)
for x,y,ang in [(-577,-63,.31),(-730,443,-.5),(-704,-308,-.31),(549,261,.56),(612,-218,.55)]:
    b=lane(x,y,ang)
    for i in (-1,0,1):
        b(-12*i,23*i,108,17,28,25,15)
        for j in range(6):
            u=17*j-44
            b(u-12*i,23*i,15,16,29,1,2)
            b(u-12*i,23*i+2,13,5,29.4,2,0)
            if R()<.65:
                for k in range(4):
                    tree(*local(x,y,ang,u-12*i+U(-7,7),23*i+U(-7,5)),30,U(2,5),R()<.28)
for x,y,ang,L in [(-575,-258,.38,150),(-620,245,-.36,104),(640,-125,-.36,95),(-850,29,-.96,180)]:
    b=lane(x,y,ang)
    b(0,0,L,53,23,40,4)
    for side in [-1,1]:
        b(0,side*24,L,4,32,11,0)
        b(0,side*9,L,14,30,7,0)
        for i in range(int(L/8)):
            b(i*8-L*.48,side*9,3.6,12,31,1,2)
    b(-24,0,3,50,34,10,19)
for x,y,w in [(-538,-169,60),(-546,37,29),(559,-346,69)]:
    disk(x,y,w,21,19,3,56)
    disk(x,y,w*.82,22,3,0,56)
    disk(x,y,w*.58,23,2,2,56)
    arc(w*.48,137,411,w*.15,27,6,1,x,y)
    for t in np.linspace(0,pi*2,26):
        if cos(3*t+.2)<.93:tree(x+cos(t)*w*.69,y+sin(t)*w*.69,22,U(2,5),sin(2*t)>.32)
    disk(x,y,w*.35,24,2,11,48)
    disk(x,y,w*.29,24.5,2,12,48)
    line(x-w*.14,y-w*.07,x+w*.23,y+w*.10,4,29,7,1)
for i in range(36):
    x=U(-955,-510);y=U(-401,460)
    if hypot(x,y)>508 and 97<abs(x-delta(y))<148:
        park(x,y,-.45,8,29,17,12)
for x,y,ang,L in [(712,142,.571,299),(-651,-465,-.33,140),(-573,370,1.22,86)]:
    b=lane(x,y,ang)
    b(0,0,L,19,59,6,1)
    b(0,0,L*.96,8,60,2,4)
    for i in range(10):
        u=(i/10.-.45)*L
        b(u,0,3,8,61,2,2)
        if i%3==0:b(u,0,6,18,54,125,5)
    b(L*.44,0,4,19,62,7,20)
send('Filter gardens and covered markets')
def walk(points,w,z):
    strip(points,w,z,4,2)
    strip(points,w*.60,z+.2,1,0)
    strip(points,w*.047,z+.29,.5,5,w*.22)
    if w>10:
        for i,(x,y) in enumerate(points):
            if i%6==2:rect(x,y,w*.43,w*.91,z-2,z+115,4)
def interchange(x,y,theta,length,width,z):
    b=lane(x,y,theta)
    b(0,0,length,width,z,20,2)
    b(0,0,length*.95,width*.68,z+1,2,5)
    for k in [-1,1]:
        b(k*length*.22,0,length*.14,width*.72,z-2,z+107,4)
        b(0,k*width*.39,length*.89,width*.13,z+6,10,0)
        for j in range(7):
            b((j-3)*.118*length,k*.235*width,length*.115,width*.18,z+U(3,6),6,pick([1,2,3]))
    b(length*.435,0,4,width*.97,z+5,7,19)
    b(-length*.29,0,1.4,width,z+7,9,1)
for L in [((-1310,-310),(-902,-202),(-990,27),(-863,69)),((-1075,774),(-891,514),(-673,338),(-418,373)),
          ((-1310,-63),(-740,83),(-563,0),(-483,115)),((-781,-791),(-667,-466),(-644,-451),(-478,-138)),
          ((-363,861),(-40,431),(109,445),(515,696)),((-1168,-253),(-736,-378),(-689,-406),(-380,-362)),
          ((590,-491),(920,-204),(768,214),(1192,328)),((1122,623),(688,443),(476,222),(469,79)),
          ((-994,421),(-826,331),(-528,395),(-309,341))]:
    walk(bz(*L),U(9,16),U(37,53))
path=bz((413,223),(676,237),(573,-41),(804,-162))
walk(path,10,82)
path=bz((632,-648),(480,-450),(454,-235),(696,-112))
walk(path,19,61)
for b in [(-608,349,.12,100,41,75),(-608,-343,-.32,84,61,64),(-537,106,-.30,64,21,47),
          (936,273,.62,157,55,64),(537,26,1.873,99,37,66),(682,92,.573,74,32,64),
          (684,292,-1.13,165,38,100),(927,107,2.11,95,48,98),(-950,-225,.83,164,53,94)]:
    interchange(*b)
send('Overpasses | exchanges')
# The damaged west garden and its spindles grew around the original circular plaza.
for a,b,d in [(173,250,148),(253,367,148),(98,229,110),(45,268,91),(79,262,164)]:
    arc(d,a,b,U(3,18),49,32,1,-1071,-68)
    arc(d+2,a,b,1,50,3,4,-1071,-68)
    for t in np.arange(a,b,11):
        roof(-1071+d*cos(t*r),-68+d*sin(t*r),13,7,54,6,2,t*r+pi/2)
for x,y,rad in [(-1071,-68,139),(-1002,521,80),(-996,-508,127),(566,390,73),(-525,-400,64),
                (-671,-271,51),(-620,-97,60),(674,-174,60),(907,-263,114),(933,-491,146)]:
    for k in range(510):
        a=U(0,6.28)
        t=rad*sqrt(R())*(.82+.17*cos(4*a)+.14*sin(a*7))
        X=x+cos(a)*t;Y=y+sin(a)*t*.74
        if hypot(X,Y)<482 or abs(X-delta(Y))<99 or X>0 and abs(gorge(X)-Y)<185:continue
        tree(X,Y,29+U(-4,4),U(2.4,9.3),.54*sin(t*.19)+.49*sin(X*.12+Y*.11)>.28)
send('Fallen orchards | remnant theatre')
# Old spillway gantry has a double heel, a broad shadow and only one surviving tongue.
axis=atan2(.64,1.)
for xx in (505,565,634,699,898):
    b=lane(xx,gorge(xx),axis)
    b(0,0,4,168,-8,4,3)
    b(3,0,1,168,-8,4,0)
    b(0,57,15,27,24,52,4)
    b(0,-63,15,23,17,67,4)
b=lane(790,183,axis)
b(0,0,89,23,65,28,0)
b(-10,0,76,13,66,7,6)
b(-10,0,74,6,68,3,3)
b(-40,0,5,23,69,4,20)
walk(bz((788,185),(774,170),(677,411),(1216,706)),8,63)
for x,y,theta,L in [(-806,538,-.2,207),(371,544,-.7,137),(1015,-144,-.46,320),(-335,-530,.32,206)]:
    b=lane(x,y,theta)
    b(0,0,L,69,41,39,0)
    for i in range(9):
        b(L*(i-4)/10.,0,L*.094,51+16*cos(i*.66),44+11*cos(i*.86),23,2)
        b(L*(i-4)/10.,0,L*.057,45+16*cos(i*.66),44.3+11*cos(i*.86),5,0)
    b(0,-33,L*1.21,7,62,10,1)
    b(.04*L,-30,L*.7,1,64,3,20)
send('Weir | buried civil works')
def render():
    w=int(sys.argv[1]) if len(sys.argv)>1 else 1680
    ca.ortho_scale=float(sys.argv[2]) if len(sys.argv)>2 else 2050
    name=sys.argv[3] if len(sys.argv)>3 else 'Planimetry'
    sc.render.resolution_x=w
    sc.render.resolution_y=w if name.startswith('AtlasO') else round(w*.5625)
    sc.render.resolution_percentage=100
    sc.cycles.samples=int(sys.argv[4]) if len(sys.argv)>4 else 3
    sc.render.filepath=str(DIR/('Art' if name.startswith('AtlasO') else 'Review')/(name+'.png'))
    if name.startswith('AtlasO'):
        bpy.ops.wm.save_as_mainfile(filepath=str(DIR/'Cistern.blend'))
    bpy.ops.render.render(write_still=True)
if __name__=='__main__':render()
