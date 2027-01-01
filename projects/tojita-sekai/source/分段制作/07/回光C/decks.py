"""The gun and the last gardener. Fixed orthographic lacquer mapped in the
girl's view; bearing, arch, hood, wrist, stone and living sprigs are separate.
The travelling stencil is projected from above, not pasted to the camera.
"""
from stage import *
from guardian import Brush,X,Y,Z
rng=Random(9319)
V=.006
def p(x,y,z):return V*Vector((x,-y,z))
def xy(a,ox,oy,scale):
    return p((a[0]-ox)/scale,(a[1]-oy)/scale,a[2])

def texture(n,im,coords,step,mode='EXTEND'):
    node=n.new('TexImage',step)
    node.image=bpy.data.images.load(str(ART/(im+'.png')),check_existing=True)
    node.extension=mode
    node.interpolation='Linear'
    n.link(coords,node.inputs[0])
    return node

def mat(name,plate,amount=.79,trans=False):
    # The hood is just in partial shade; the garden gobo runs from the back
    # wall to the face of the watch according to the receiver's depth.
    m=bpy.data.materials.new(name)
    n=Nodes(m)
    u=n.new('TexCoord',-7)
    u.object=light
    pigment=texture(n,plate,u.outputs['UV'],-5)
    rel=u.outputs['Object']
    skew=n.new('VectorMath',-6)
    skew.operation='MULTIPLY'
    n.link(rel,skew.inputs[0]);skew.inputs[1].default_value=(.121,.154,.041)
    d=n.new('VectorMath',-5);d.operation='ADD'
    n.link(skew.outputs[0],d.inputs[0]);d.inputs[1].default_value=(.5,.5,0.)
    if winter:
        haze=n.noise(d.outputs[0],3.7,3,-4)
        ring=n.ramp(haze,[(.2,'304483'),(.465,'455e99'),(.563,'fbedf1'),(.601,'fffff5'),(.95,'fff2cc')],-3)
        paint=n.mix(pigment.outputs[0],ring,.53*amount,1,'MULTIPLY')
    else:
        leaves=texture(n,'Wind_Stencil',d.outputs[0],-4,'REPEAT')
        glint=n.noise(d.outputs[0],5.8,3,-3)
        comp=n.maths('MULTIPLY_ADD',glint,1.12,leaves.outputs[0],-2)
        shade=n.ramp(comp,[(.31,'fffbe4'),(.57,'fff5d0'),(.62,'dadaed'),(.73,'65619d'),(.83,'465092'),(1.,'354178')],-1)
        paint=n.mix(pigment.outputs[0],shade,amount*.77,2,'MULTIPLY')
        sun=n.maths('MULTIPLY_ADD',comp,-5.7,3.36,1)
        sun=n.maths('MAXIMUM',sun,0.,level=2)
        paint=n.mix(paint,linear('ffe5a0'),n.maths('MULTIPLY',sun,.17*amount,level=3),4,'ADD')
    if trans:
        alpha=n.new('BsdfTransparent',3);emit=n.new('Emission',5)
        n.link(paint,emit.inputs[0])
        mix=n.new('MixShader',6)
        n.link(pigment.outputs[1],mix.inputs[0]);n.link(alpha.outputs[0],mix.inputs[1]);n.link(emit.outputs[0],mix.inputs[2])
        n.link(mix.outputs[0],n.new('OutputMaterial',7).inputs[0])
    else:n.emit(paint,6)
    return m

def project(name,pts,faces,mapping,material,bevel=0):
    o=make(name,[p(*q) for q in pts],faces,material,False,bevel*V)
    tex=o.data.uv_layers.new(name='Fixed drawing')
    data=np.array(mapping,'f')
    tex.data.foreach_set('uv',data[np.array([x.vertex_index for x in o.data.loops])].ravel())
    return o
def mapped(name,pts,faces,m,bevel=0):
    return project(name,pts,faces,[(x/W,1-y/H) for x,y,z in pts],m,bevel)
def plate(name,xy,z,m,thick=0.):
    pts=[(x,y,z) for x,y in xy]
    faces=[tuple(range(len(pts)-1,-1,-1))]
    if thick:
        k=len(pts)
        pts.extend((x,y,z-thick) for x,y in xy)
        for i in range(k):
            j=(i+1)%k
            faces.append((i,j,j+k,i+k))
        faces.append(tuple(range(k,2*k)))
    return mapped(name,pts,faces,m)
def wall(name,x,y,r,b,z,m,d=0):
    return plate(name,[(x,y),(r,y),(r,b),(x,b)],z,m,d)
def emboss(name,cx,cy,sections,m,res=96,bevel=0):
    pts=[];faces=[]
    for r,d in sections:
        for i in range(res):
            a=i*tau/res
            x,y=r if isinstance(r,tuple) else (r,r)
            pts.append((cx+x*cos(a),cy+y*sin(a),d))
    for h in range(len(sections)-1):
        for i in range(res):
            k=h*res+i;l=h*res+(i+1)%res
            faces.append((k,l,l+res,k+res))
    return mapped(name,pts,faces,m,bevel)

def keywind(o,bounds,dx,phase,fr0,fr1):
    x,y,r,b=bounds
    key=o.shape_key_add(name='Root')
    orig=np.empty((len(key.data),3),'f')
    key.data.foreach_get('co',orig.ravel())
    t=np.clip((orig[:,1]/V+b)/(b-y),0.,1.)
    h=(orig[:,0]/V-x)/(r-x)
    for i,v in enumerate([0.,.19,.34,.46,.68,.83,1.]):
        k=o.shape_key_add(name='Gust '+str(i))
        q=orig.copy()
        beta=6.1*v-.91*t+phase-.52*h
        wave=.66*np.cos(beta)+.26*np.sin(1.62*beta-.95)-.32
        q[:,0]+=V*dx*wave*t**1.69
        q[:,1]-=V*abs(dx)*wave**2*.28*t**1.5
        q[:,2]+=V*dx*np.sin(beta)*t*.32
        k.data.foreach_set('co',q.ravel())
        for j,t0 in enumerate([0.,.19,.34,.46,.68,.83,1.]):
            if abs(j-i)>1:continue
            k.value=float(j==i)
            k.keyframe_insert('value',frame=round(fr0+t0*(fr1-fr0)))

def windcut(n,bounds,z,dx,phase,flip=False):
    m=mat(n+' | standing colour',n,.6,True)
    pts=[];faces=[];uv=[]
    x0,y0,x1,y1=bounds
    for j in range(19):
        for i in range(13):
            u,v=i/12,j/18
            pts.append((x0+u*(x1-x0),y0+v*(y1-y0),z+3*sin(i+v)))
            uv.append((1-u if flip else u,1-v))
            if i and j:
                k=j*13+i
                faces.append((k-14,k-1,k,k-13))
    o=project(n,pts,faces,uv,m)
    keywind(o,bounds,dx,phase,lo,hi)
    return o

def projection():
    global light
    group('00 | The light and the observer')
    light=add('Trees between the sun and the wall')
    light.empty_display_size=.17
    for u,x,y in [(0.,-453,-143),(.28,-294,-102),(.56,37,14),(.83,323,134),(1.,476,157)]:
        light.location=p(W*.5+x,H*.5+y,0.)
        light.rotation_euler=(.23,-.48,.15+.036*u)
        light.keyframe_insert('location',frame=lo+round((hi-lo)*u))
        light.keyframe_insert('rotation_euler',frame=lo+round((hi-lo)*u))
    pos=xy((960.,540.,0.),origin[0],origin[1],scale)
    sc.camera=camera('Lens | still',pos+Z*15,pos,ortho=V*1920/scale)

def metalwork():
    wallmat=mat('Ice and chalk','Ice_Rim',.79)
    rim=mat('Rolled rim','Ice_Rim',1.)
    shell=mat('Broken masonry','Ice_Rim',.92)
    edge=mat('Snowpack','Ice_Rim',.49)
    inside=mat('Rifled barrel','Ice_Rim',.26)
    group('10 | Salient gate | ramparts')
    wall('Distant ridge',0,0,W,H,-292,wallmat)
    wall('Embrasure | rear',200,200,1714,681,-232,shell,52)
    for s in (-1,1):
        def path(title,pts,z,m,t):
            plate(title,[(950+s*x,y) for x,y in pts],z,m,t)
        path('Supporting strut',[(382,163),(467,154),(516,202),(617,632),(384,651)],-187,shell,80)
        path('Buttress',[(392,334),(543,315),(664,661),(435,667)],-128,wallmat,94)
        path('Buttress | snow',[(380,329),(444,306),(515,303),(562,337),(391,354)],-115,edge,15)
        path('Barrel | swivel',[(171,301),(450,319),(447,460),(179,466)],-96,shell,60)
        path('Trunnion plate',[(179,300),(320,299),(323,482),(180,492)],-72,rim,27)
        for j in range(4):
            x=950+s*308;y=322+50*j
            emboss('Clamping head',x,y,[(8.1,-72),(7.6,-66),(4.3,-65),(.01,-65)],rim,6)
    group('11 | Artillery | true bore, jacket, steel ridges')
    cx,cy=952,342
    emboss('Muzzle | outer sleeve',cx,cy,[(246,-279),(251,38),(248,42),(205,42),(199,37)],rim)
    emboss('Muzzle | barrel',cx,cy,[(200,38),(181,-63),(162,-123),(110,-201),(60,-277),(.01,-277)],inside)
    # Helical lands in the bore; depth shortens to a vanishing point.
    for j in range(24):
        pts=[];faces=[]
        for i in range(22):
            t=i/21
            r=199.-128.*t
            for side in (-1,1):
                a=j*tau/24.+1.24*t+.035*side
                pts.append((cx+r*cos(a),cy+r*sin(a),39-301*t**.73))
            if i:faces.append((2*i-2,2*i,2*i+1,2*i-1))
        mapped('Rifling | land',pts,faces,inside)
    group('12 | Snow shelf and iced hardware')
    plate('Facing | snow',[(703,270),(734,199),(798,119),(871,83),(943,67),(1036,80),
           (1111,124),(1167,195),(1088,178),(996,118),(942,109),(832,135),(759,208),(724,282)],48,edge,28)
    plate('Melt lip',[(691,334),(718,339),(704,394)],55,rim,19)
    wall('Foundation | inset',636,560,1283,680,-99,shell,53)
    wall('Foundation | coping',658,593,1262,606,-87,edge,12)
    wall('Snowbed',0,681,1920,H,7,edge,48)
    group('13 | Primroses in the wind')
    for rect,z,t,direction in [((1617,507,1969,856),106,.1,1),
            ((1340,603,1760,924),155,1.01,0),((90,643,507,933),161,.36,0)]:
        windcut('Primrose',rect,z,57.,t,direction)
    melt()
    spindrift()

def melt():
    group('14 | A drop. Pendant, free, first fall')
    glass=bpy.data.materials.new('Crystalline edge | two-sided lake lens')
    n=Nodes(glass)
    geom=n.new('NewGeometry',-4)
    a=n.new('VectorMath',-3);a.operation='DOT_PRODUCT'
    n.link(geom.outputs['Normal'],a.inputs[0])
    a.inputs[1].default_value=(-.48,.71,.48)
    w=n.maths('MULTIPLY_ADD',a.outputs['Value'],.5,.5,level=-2)
    sky=n.ramp(w,[(0.,'406e9d'),(.135,'b7e4ff'),(.269,'fafbff'),(.38,'469bd0'),
             (.565,'99d4eb'),(.656,'203d73'),(.916,'3975b4'),(.933,'ffffff'),(1.,'fffef8')],-1)
    facing=n.new('LayerWeight',0)
    k=n.maths('MULTIPLY_ADD',facing.outputs['Facing'],3.6,-1.54,level=1)
    glaze=n.mix(sky,linear('f7ffff'),k,2)
    body=n.new('Emission',3);n.link(glaze,body.inputs[0])
    refract=n.new('BsdfRefraction',3)
    refract.inputs['IOR'].default_value=1.33
    refract.inputs['Roughness'].default_value=.019
    mix=n.new('MixShader',4)
    mix.inputs[0].default_value=.23
    n.link(body.outputs[0],mix.inputs[1]);n.link(refract.outputs[0],mix.inputs[2])
    n.link(mix.outputs[0],n.new('OutputMaterial',5).inputs[0])
    faces=[]
    def contour(f):
        t=(f-9399)/32
        k=max(0.,f-9423)
        release=min(1.,k/2.5)
        w=4.7+6.8*min(1,t*1.22)
        h=5.4+9.*min(1.,t*1.4)+3.2*sin(pi*release)
        points=[]
        for j in range(27):
            v=j/26
            radius=w*(sin(v*pi)**.61)*(1.-.41*cos(pi*v)*(1.-.75*release))
            y=387+2*h*v+1.04*k*k+release*4.
            for i in range(40):
                alpha=tau*i/40
                points.append(p(705.+radius*cos(alpha)-1.41*v*t,y,74+radius*sin(alpha)))
        return points
    for j in range(26):
        for i in range(40):
            a=j*40+i;b=j*40+(i+1)%40
            faces.append((a,b,b+40,a+40))
    o=make('Drop | volume held by its lip',contour(9399),faces,glass,True)
    o.shape_key_add(name='Contact')
    timeline=[9399,9408,9418,9423,9424,9425,9427,9429,9430,9431]
    for i,f in enumerate(timeline[1:],1):
        key=o.shape_key_add(name='Melting at '+str(f))
        key.data.foreach_set('co',np.array(contour(f),dtype='f').ravel())
        for j,q in enumerate(timeline):
            if abs(j-i)<=1:
                key.value=float(i==j)
                key.keyframe_insert('value',frame=q)
    thread=rod('Drop | meniscus',[p(705,386,69),p(704.8,396,73)],1.36*V,glass)
    for f,r in [(9399,1.),(9422,1.),(9424,.57),(9425,.04),(9426,.0)]:
        thread.data.bevel_depth=r*1.36*V
        thread.data.keyframe_insert('bevel_depth',frame=f)

def spindrift():
    group('15 | Wind shears snow from the ledges')
    # Asymmetric flurries only in the lee of an actual snowbank.
    snow=[paint('Powder | '+str(j),p0) for j,p0 in enumerate([
         ['b7c6e6','c9d3f3','ecf6fc','fff8fd','ffffff','ffffff'],
         ['7f9dc6','93afd9','b5cde7','e8f4ff','e4f9ff','ffffff']])]
    for j,(sx,sy,width,z,release,n) in enumerate([(821,120,180,58,9398,115),
          (322,308,130,21,9406,112),(1126,320,140,62,9418,107),
          (990,620,370,74,9402,166),(510,652,110,116,9416,55)]):
        for index in range(3):
            puff=Brush()
            for i in range(n//3):
                x=rng.uniform(-.43,.48)
                length=rng.uniform(.8,4.)**1.19
                a=p(sx+x*width,sy+4*sin(6*x)-rng.gauss(0.,7.+index*3),z+rng.uniform(.0,17.))
                puff.leaf(a,a+X*V*length*1.8+Y*V*length*.54,Y,V*rng.uniform(.39,1.69),Z,0.,0.,3,3)
            ob=puff.finish('Spindrift | blown crest',snow[int(index==2)])
            r=release+index*2
            center=p(sx,sy,z)
            for v in ob.data.vertices:v.co-=center
            for i,(t,k) in enumerate([(-1,.0),(0,.23),(4,.9),(11,1.),(18,.62),(25,.0)]):
                u=max(0.,t/25.)
                ob.location=center+p((181+79*index)*u,-(45+12*index)*sin(u*1.97)+17*u*u,16*u)
                ob.scale=(k*(.64+u),k*(.48+1.45*u),k)
                ob.rotation_euler[2]=.17*sin(3*u+j)-.09
                ob.keyframe_insert('location',frame=r+t)
                ob.keyframe_insert('rotation_euler',frame=r+t)
                ob.keyframe_insert('scale',frame=r+t)

def lastlight():
    group('21 | Plaster, window and the old stairs')
    m=mat('Limestone under the tree','GardenClean',1.02)
    cloth=mat('Indigo wool','GardenClean',.706)
    plaster=mat('Old clay render','GardenClean',.9)
    brass=mat('The stopped watch','GardenClean',.98)
    wall('Wall | light well',0,0,W,H,-311,m)
    wall('Chalk wall',242,0,W,716,-217,m,44)
    wall('Window',1256,0,W,297,-176,plaster,44)
    for i in range(8):
        y=288+i*57
        wall('Stair '+str(i),0,y,255,y+57,-225+21*i,plaster,46)
    for i in range(4):wall('Timber rail '+str(i),982,410+84*i,W,473+84*i,-118,plaster,49)
    wall('Ledge under the frame',1050,809,W,941,8,m,56)
    group('22 | The still figure')
    plate('Seated coat',[(276,417),(376,328),(452,343),(605,268),(784,246),(954,251),
           (1101,335),(1211,611),(1183,678),(1353,841),(1237,864),(1291,941),(460,941),
           (498,853),(514,742),(627,561),(516,496),(287,490)],49,cloth,82)
    plate('Cowl',[(618,366),(640,236),(702,136),(798,93),(852,113),(931,189),
          (988,318),(869,425),(771,497),(687,440)],96,cloth,55)
    plate('Satchel',[(755,644),(1051,650),(1190,818),(803,922)],87,cloth,58)
    wall('Stone support',246,494,560,941,93,plaster,117)
    plate('Sleeve',[(272,448),(371,342),(449,359),(547,427),(524,487),
          (470,519),(310,481)],113,cloth,70)
    plate('The last reach',[(368,443),(429,415),(470,439),(518,526),(551,567),
          (518,653),(414,662),(411,522)],144,cloth,34)
    emboss('Pocketwatch | bezel',433,446,[((31,22),145),((28,18),150),((24,15),151),(.1,150)],brass,48)
    group('23 | Plants in the folds of her coat')
    for name,box,z,dx,phase in [('Sleeve',(462,378,561,489),159,17.,1.7),
           ('Bouton',(963,393,1115,536),83,23.,.6),
           ('Wallflower',(361,747,512,864),184,27.,1.8),
           ('Balcony',(1175,450,1432,704),2,27.,-.78)]:
        windcut(name,box,z,dx,phase)
    group('24 | Ivy in front of the lens')
    for i,(x0,y0,x1,y1,size,phase) in enumerate([
           (1406,24,936,668,23,1.81),(121,50,324,416,28,.68),
           (1742,122,1448,764,37,.7),(573,-112,318,341,17,2.51)]):
        leaf=Brush()
        for u in (-.71,0,.71):
            t=Vector((cos(u),sin(u),0.))
            leaf.leaf(-X*.09,t*size*V*(1.-abs(u)*.43),Z.cross(t),size*V*.32,Z,V*3.,0.)
        o=leaf.finish('Detached leaf',paint('Birch '+str(i),[
          '485984','64857b','97a86f','cbd17d','dde78d','fcf1a4'],rim=.19))
        for j in range(7):
            f=lo+j*6
            t=j/6
            o.location=p(x0+(x1-x0)*t+91*sin(6*t+phase),y0+(y1-y0)*t-53*sin(4*t+phase),216.+87*t)
            o.rotation_euler=(phase+.71*j,.25+.78*sin(.62*j+phase),.73*j+phase)
            o.keyframe_insert('location',frame=f)
            o.keyframe_insert('rotation_euler',frame=f)

def construct(mode,tag,test):
    global sc,lo,hi,winter,W,H,origin,scale
    winter=mode=='snow'
    if winter:W,H,lo,hi,origin,scale=1920,819,9399,9431,(747.-960.*1.244,50.),1.244
    else:W,H,lo,hi,origin,scale=1672,941,9432,9468,(0.,36.),1.149
    sc=scene('Snow in the bore' if winter else 'Where her garden grew',1920,1080,3)
    sc.frame_start=lo;sc.frame_end=hi
    sc.cycles.max_bounces=4
    sc.render.filepath=str(WORK/tag/'####.png')
    projection()
    if winter:metalwork()
    else:lastlight()
    sc.frame_set(lo)
    for image in bpy.data.images:
        if image.source=='FILE' and not image.packed_file:image.pack()
    save(OUT/(tag+'.blend'))
    if test:
        for f in [lo,(lo+hi)//2,hi]:
            sc.frame_set(f)
            snap(sc,sc.camera,REV/(tag+str(f)+'.png'),1920,1080)
if __name__=='__main__':construct(*sys.argv[1:3],'--test' in sys.argv)

