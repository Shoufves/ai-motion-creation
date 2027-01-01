"""Daylight meadow. Hand-built geometry, identical scene in elevation and from the girl."""
from stage import *
import guardian as cg
from guardian import Brush,X,Y,Z
rng=Random(8010)
def stonework():
    global white,pearl,blue,light,mist,lawn
    white=paint('Pillar | pale ceramic',['8887ae','b7b4ce','cfd4e2','fff4e9','fffffb','ffffff'],fog=.020)
    pearl=paint('Viaduct | joint',['8685b8','868abd','b8bdd7','f4efe9','fff6fa','ffffff'],fog=.023)
    blue=paint('Towers | blue enamel',['636da1','6d96b3','91c9dc','b3d4e5','d2e5fa','ffffff'],fog=.022)
    light=paint('Milk-glass',['e7e9f5','ffedea','fff3f4','fffffe','ffffff','ffffff'],fog=.03)
    lawn=paint('White timothy',['9fada7','afc19f','c2d3a3','eceac9','fff7dc','fffefa'],fog=.04)
    mist=paint('Terraces',['9794ae','af98ac','d6c9e1','f1e7ed','fff8eb','ffffff'],fog=.028)
    group('20 | The old aerial line')
    def plinth(name,x,y,low,high,w,d,top,material,bev=0.02,shear=0):
        points=[]
        for z,v,s in [(low,1,0),(high,top,shear)]:
            for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]:
                points.append((x+a*v*w+s,y+b*v*d,z))
        faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
        return make(name,points,faces,material,False,bev)
    for x,y,w,h in [(3.67,-7.24,.61,13.),(-7.92,-9.65,.495,8.83),
                     (4.85,-15.29,.38,6.9),(-10.2,-26.4,.83,6.8)]:
        b=2 if abs(y)>9 else 1
        plinth('Pale pier',x,y,-.39,h,w,w*.7,.81,white)
        plinth('Return lip',x+w*.82,y,-.1,h,w*.236,w*.83,.75,pearl)
        plinth('Vertical porcelain',x-w*.8,y,-.12,h*.86,w*.33,w,.68,pearl)
        plinth('Vine slot',x-w*.57,y+w*.71,.0,h,w*.093,w*.114,.86,blue)
        plinth('Footing',x,y,-.2,1.24*b,w*1.61,w*1.68,.68,white)
        plinth('Footing',x,y,1.13*b,1.39*b,w*1.30,w*1.34,1.03,pearl)
    plinth('Cathedral | atrium',4.36,-12.44,0,4.16,.72,.49,.58,white,.04)
    plinth('Cathedral | lower lock',4.78,-12.61,2.11,3.96,.55,.46,.77,pearl)
    for j in range(6):
        x=4.+.27*j
        plinth('Cathedral | upper crown',x,-12.13,3.11,4.6+1.72*sin(.69*j)**2,.17,.27,.16,pearl if j%2 else white)
        plinth('Cathedral | rib',x-.09,-11.86,2.74,3.64+.38*sin(.69*j)**2,.043,.061,.5,blue)
    # Level rails supported by swept brackets, one into the left bank, one
    # receding toward the hearth. Head and shoulder hold sky, not the deck.
    def viaduct(start,end,height,N):
        start,end=Vector(start),Vector(end)
        slope=(end-start).normalized()
        cross=slope.cross(Z)
        def beam(a,b,w,h,m):
            pts=[p+cross*i*w+Z*j*h for p in (a,b) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
            make('Whiteway | span',pts,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],m,False,.008)
        beam(start,end,.268,.145,pearl)
        beam(start+Z*.095,end+Z*.095,.302,.073,white)
        beam(start+Z*.22,end+Z*.22,.218,.03,blue)
        for i in range(N+1):
            p=start.lerp(end,i/N)
            plinth('Buttress',p.x,p.y,-.07,p.z-.2,.19,.14,.69,white)
            for sign in [-1,1]:
                if (i==0 and sign<0) or (i==N and sign>0):continue
                beam(p-Z*.89,p+slope*sign*.91-Z*.11,.087,.081,pearl)
            plinth('Splice',p.x,p.y,p.z-.37,p.z+.14,.231,.245,1.18,white)
    viaduct((3.67,-7.24,3.43),(23.,3.46,3.43),3.43,6)
    viaduct((3.67,-7.24,2.84),(4.78,-19.65,2.84),2.84,4)
    viaduct((-7.92,-9.65,.835),(12.,-23.3,.835),.835,7)
    viaduct((-7.92,-9.65,3.15),(-21.,-10.,3.15),3.15,5)
    group('21 | The city, beyond the meadow')
    for i in range(84):
        x=rng.uniform(-24,24); y=rng.uniform(-39.,-21.)
        h=rng.uniform(.7,3.4)+4.3*abs(cos(x*.292))**17
        w=rng.uniform(.12,.64)
        plinth('City at dawn',x,y,-1,h,w,w*.57,.54,pearl if i%3 else blue)
        if i%3:
            plinth('Lance',x,y,h,h+rng.uniform(.41,4.5),w*.53,w*.34,.06,white)
            plinth('Gallery',x+w*.54,y+w*.21,.18,h,.052,.074,.74,white)
    for x,y,w,h in [(6.8,-15.,.6,5.8),(4.97,-16.,.82,3.1),
                    (-9.75,-15.1,.41,4.26),(-9.1,-16.,.56,3.53)]:
        plinth('White lance',x,y,0,h,w,w*.48,.13,white,.025,.112)
        plinth('Inlay',x,y+w*.16,.0,h*.91,w*.37,w*.35,.018,blue)
        plinth('White spire',x+w*.76,y,.0,h*.825,w*.43,w*.34,.63,pearl)

def white_field():
    group('22 | Meadow | wildflowers')
    floor=bpy.data.materials.new('Meadow | lane and shadows')
    n=Nodes(floor)
    pos=n.new('NewGeometry',-4).outputs['Position']
    sep=n.new('SeparateXYZ',-3);n.link(pos,sep.inputs[0])
    flow=n.noise(pos,.93,4,-2)
    pigment=n.noise(pos,13.,2,-2)
    line=n.maths('MULTIPLY_ADD',sep.outputs['X'],.105,sep.outputs['Y'],-1)
    line=n.maths('MULTIPLY_ADD',flow,.32,line,0)
    line=n.maths('ADD',line,3.51,1)
    m=n.maths('ABSOLUTE',line,0,level=2)
    edge=n.maths('MULTIPLY_ADD',m,4.2,-2.3,level=3)
    grad=n.maths('MULTIPLY_ADD',flow,.74,n.maths('MULTIPLY',pigment,.26,level=0),1)
    v=n.ramp(grad,[(0,'686b96'),(.469,'b7afc4'),(.51,'efe2d7'),(.55,'fffaee'),(.9,'fff5e8')],3)
    t=n.ramp(grad,[(0,'868aad'),(.41,'8aa7a0'),(.46,'a8c290'),(.55,'cdcd93'),(.69,'ffe6bc')],3)
    grass=n.mix(v,t,edge,4)
    far=n.maths('MULTIPLY_ADD',n.new('CameraData',3).outputs['View Distance'],.054,-.17,5)
    n.emit(n.mix(grass,linear('f8eeed'),far,6),7)
    make('Field',[(-55.,4.,-.014),(55.,4.,-.014),(55.,-56.,-.014),(-55.,-56.,-.014)],[(0,3,2,1)],floor)
    def path(x,y):return abs(y+.105*x+3.67)<.59+.076*sin(x*7.)
    leaves=[Brush() for _ in range(5)]
    petals=[Brush() for _ in range(5)]
    leafcolors=[paint('Timothy '+str(i),p,fog=.058) for i,p in enumerate([
        ['7f8aa2','8bab9f','99bd95','c8d774','dee996','fffdd1'],
        ['878e87','a1b897','c4d39a','e9e6bb','fff9e1','ffffff'],
        ['836d92','739694','6eb687','95d87e','efe996','fcffdc'],
        ['948993','a5a0bc','afccab','b9d9b6','fbe4b1','fffaec'],
        ['b3a6ae','c0b4bc','ddd2de','fceee9','fffffc','ffffff']])]
    flowercolors=[paint('Wildflower '+str(i),p,fog=.065) for i,p in enumerate([
        ['bf6d89','e27d95','fe92a0','ffb9bd','ffd6d1','ffd7bc'],
        ['e47ca2','f7a5b1','ffacae','ffccd4','fff3f6','fffbe4'],
        ['c29abe','d4becd','eadeee','fffef4','fffde4','ffffff'],
        ['dc9561','f4ac49','ffdf72','ffefbb','fffadc','fffdf8'],
        ['b7aba9','cbb2ca','f3dfee','fffbeb','fffcf4','ffffff']])]
    # Tufts and drifts, not a tiled noise field.
    for i in range(771):
        x=rng.uniform(-8.,8.)
        y=rng.uniform(-11.,.76)
        tall=(.19+.43*(sin(x*1.8-y*2.9)**2))*(1 if abs(x)>.4 else .23)
        kind=rng.randrange(5)
        tone=rng.randrange(4)
        for j in range(16):
            u=x+rng.gauss(0,.21)
            v=y+rng.gauss(0,.18)
            if path(u,v) or (abs(u)<.35 and v>-.4):continue
            start=Vector((u,v,-.021))
            length=rng.uniform(.16,.48)*tall
            if abs(u)>1. and v>-.15:length+=.18
            end=start+Vector((length*rng.uniform(-.16,.43),rng.uniform(-.09,.09),length))
            side=Vector((.92,rng.uniform(-.8,.8),.06))
            leaves[tone if j%3 else 4].leaf(start,end,side,rng.uniform(.005,.016),Y,.035,.037,2,4)
            if j%4==0 and i%3:
                size=rng.uniform(.011,.035)*(1.-.41*(v<-4.))
                chosen=kind if j%3 else 2
                for p in range(6):
                    q=(p+rng.random()*.14)*tau/6
                    vec=cos(q)*X+sin(q)*(Z*.82-Y*.47)
                    petals[chosen].leaf(end,end+vec*size+Z*.004,vec.cross(Y),size*.54,Z,.003,0.,2,3)
    for ob,mat in zip(leaves+petals,leafcolors+flowercolors):ob.finish(mat.name,mat)
    trees=[Brush() for _ in range(4)]
    group('23 | Birch and trailing ivy')
    canopy=[Brush() for _ in range(4)]
    bark=paint('Trunk | birch',['605c80','72668b','a496a5','caa086','ddd0a5','eeedbc'],fog=.055)
    for x,y,h,w in [(-2.21,-3.25,1.54,.55),(2.59,-5.55,2.22,.72),
                    (-4.87,-7.21,1.3,.43),(2.33,-8.9,1.89,.68),(2.632,-1.23,2.27,.865)]:
        base=Vector((x,y,0.))
        top=base+Vector((rng.uniform(-.11,.24),-.11,h))
        rod('Birch',[base,top],.017*h,bark)
        for i in range(24):
            b=base.lerp(top,rng.uniform(.43,.89))
            d=top+Vector((rng.uniform(-w,w),rng.uniform(-.64,.64)*w,rng.uniform(-.74,.54)*w))
            rod('Twig',[b,b.lerp(d,.56)-Z*.044+X*.04,d],.0056,bark)
            col=rng.randrange(4)
            canopy[col].ball(d,w*.165,7)
            for j in range(159):
                v=Vector((rng.gauss(0,.112),rng.gauss(0,.075),rng.gauss(0,.106)))
                if v.length>.233:continue
                k=d+v*w
                ang=rng.random()*tau
                length=rng.uniform(.021,.089)*w
                ray=X*cos(ang)+Z*sin(ang)
                tip=k+(ray+Y*.27)*length
                canopy[col].leaf(k,tip,Y.cross(ray),rng.uniform(.27,.55)*length,Y,.02,0.,2,4)
    for i,b in enumerate(canopy):
        m=bpy.data.materials.new('Leaf masses | '+str(i))
        t=Nodes(m)
        p=t.new('NewGeometry',-5).outputs['Position']
        v=t.noise(p,2.38,3,-4)
        j=t.noise(p,23,3,-4)
        g=t.maths('MULTIPLY_ADD',v,.746,t.maths('MULTIPLY',j,.254,level=-3),-2)
        tone=t.maths('ADD',g,.02*(i-1),level=-1)
        r=t.ramp(tone,[(.17,'7880a5'),(.394,'728fa2'),(.431,'81ae92'),(.493,'8bc789'),(.528,'bed889'),(.566,'d9e899'),(.629,'f5f7c4'),(.742,'fff6d3')],1)
        a=t.maths('MULTIPLY_ADD',t.new('CameraData',-1).outputs['View Distance'],.056,.026,level=1)
        t.emit(t.mix(r,linear('f4e7f9'),a,2),3)
        b.finish('Crown wash '+str(i),m)
    for x,y in [(3.67,-6.81),(-7.8,-9.19),(3.45,-6.54),(-6.9,-9.14)]:
        for i in range(21):
            a=Vector((x+rng.gauss(0,.22),y,rng.uniform(2.1,3.1)))
            b=a-Z*rng.uniform(.47,1.94)
            for j in range(48):
                p=a.lerp(b,j/48)+X*rng.gauss(0,.051)+Y*rng.uniform(-.045,.054)
                trees[j%3].leaf(p,p+Vector((rng.uniform(.055,.168)*(-1)**j,rng.uniform(-.056,.081),rng.uniform(-.162,-.04))),X,.043,Y,.023,0.,3,4)
    blossoms=[Brush() for i in range(4)]
    for i in range(516):
        x=rng.uniform(-5.2,5.2)
        y=rng.uniform(-6.1,.46)
        if abs(x)<.45 or (abs(x)<.98 and y>-.12):continue
        size0=rng.uniform(.44,1.35)
        if sin(x*2.37+y*3.19)+cos(y*4.-x*.21)<-.02:continue
        k=rng.choice([0,1,1,2,2,3])
        for j in range(13):
            start=Vector((x+rng.gauss(0,.21),y+rng.gauss(0,.112),.0))
            if path(start.x,start.y):continue
            end=start+Z*rng.uniform(.113,.231)*size0+X*.045
            trees[(i+j)%2].leaf(start,end,X,.011,Y,.004,.03,2,4)
            radius=rng.uniform(.013,.027)*size0
            for m in range(5):
                ang=(m+.06*i)*tau/5
                vec=X*cos(ang)+Z*sin(ang)
                blossoms[k].leaf(end,end+vec*radius,Y.cross(vec),radius*.61,Y,.01,0.,2,4)
    for b,m in zip(trees,leafcolors):b.finish('Leaf drifts',m)
    for b,m in zip(blossoms,flowercolors):b.finish('Flower banks',m)

def sky():
    group('24 | Daylight')
    mat=bpy.data.materials.new('Weather | milk light')
    n=Nodes(mat)
    world=n.new('NewGeometry',-4).outputs['Position']
    v=n.new('SeparateXYZ',-3)
    n.link(world,v.inputs[0])
    z=n.maths('MULTIPLY_ADD',v.outputs['Z'],.037,.26,level=-2)
    noise=n.noise(world,.052,4,-1)
    sun=n.maths('MULTIPLY_ADD',noise,-.76,z,0)
    hue=n.ramp(sun,[(0,'fff4ed'),(.29,'f9e7ec'),(.45,'f4dfee'),(.63,'abd2ef'),(.9,'8ec4fa')],1)
    wc=n.noise(world,.19,6,0)
    backs=n.ramp(wc,[(0,'848486'),(.38,'99989e'),(.498,'aca5a9'),(.583,'f6e5e9'),(.85,'fefefd')],1)
    n.emit(n.mix(hue,backs,.32,2,'SCREEN'),3)
    make('Morning', [(-90,-58,-21),(90,-58,-21),(90,-58,80),(-90,-58,80)],[(0,3,2,1)],mat)

def repair():
    for p in bpy.data.collections['01 | Helmet and neck'].objects:
        if not p.name.startswith(('Neck','Collar')):
            p.location.z+=11.*cg.U
    for obj in bpy.data.collections['02 | Ribcage and lumbar'].objects:
        if obj.name.startswith('Chest | rounded'):
            for v in obj.data.vertices:
                v.co.z-=.022*max(0,min(1,(v.co.z-1.24)*4.))
    cg.tube('Neck | spacer',(0,344,196),(0,350,169),19,cg.iron)
    for s in (-1,1):
        cg.tube('Neck | rod',(s*19,353,199),(s*19,360,166),3,cg.rind)

def assembly(tag,prod=False):
    sc=scene('Summer | a gift',1920,1080,14 if prod else 4)
    cg.construct();repair()
    stonework();white_field();sky()
    a,b=cg.plant_cameras()
    b.data.lens=24.8
    b.data.shift_y=-.050
    sc.camera=b
    sc.frame_start=9469;sc.frame_end=9502;sc.frame_set(9469)
    sc['camera_notes']='A: level elevation, 1.93 m. B: eye level, rigid gift. Render B at 16:9.'
    if prod:save(OUT/(tag+'.blend'))
    if not prod:
        for c in bpy.data.collections:
            if c.name[0]=='2':c.hide_render=True
        snap(sc,a,REV/(tag+'A.png'),924,826)
        for c in bpy.data.collections:c.hide_render=False
    snap(sc,b,REV/(tag+'B.png'),1920,1080)

if __name__=='__main__':assembly(sys.argv[1],'--save' in sys.argv)
