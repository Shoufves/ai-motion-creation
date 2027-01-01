"""The kneeling bearer. All distances are derived from joint centres.
Separate process from guardian.py; no scene data are edited in place.
"""
from stage import *
import guardian as g
import meadow as garden
U=.0049
X,Y,Z=g.X,g.Y,g.Z
rng=Random(4397)
def P(x,y,d):return U*Vector((x,y-260,582-d))
def cell(name):
    global assembly
    assembly=group(name)
    return assembly

def polygon(name,points,offset,mat,b=.86):
    pts=[P(*p) for p in points]
    delta=U*Vector((offset[0],offset[1],-offset[2]))
    if (pts[1]-pts[0]).cross(pts[2]-pts[1]).dot(delta)>0:pts=pts[::-1]
    n=len(pts)
    faces=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]
    faces+=[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    return make(name,pts+[p+delta for p in pts],faces,mat,False,b*U)

def panel(name,shape,y,mat,b=1.,th=4.,rake=.0,side=0.):
    return polygon(name,[(x,y-rake*(d-221.)-side*abs(x),d) for x,d in shape],
                   (0,-th,0),mat,b)
def pin(name,a,b,r,m,segments=16):
    return g.limb(name,a,b,[(0,r,r,1.),(1,r,r,1.)],m,min(.64,.24*r),N=segments)
def between(a,b,t):
    return tuple((1.-t)*u+t*v for u,v in zip(a,b))
def offset(a,v):return tuple(x+y for x,y in zip(a,v))
def ram(name,a,b,r,k):
    pin(name+' | exposed',a,b,r*.59,argent)
    def seg(x,y,t,m):pin(name,between(a,b,x),between(a,b,y),r*t,m)
    seg(.02,.57,1.,k);seg(.08,.12,1.04,coal)
    seg(.53,.61,1.11,brass);seg(.61,.65,.87,coal)
    seg(.85,.92,.79,copper)
    seg(.92,1.,1.019,steel)
def bolt(p,r=2.5,normal=(0,1,0),mat=None):
    def end(t):return offset(p,[r*v*t for v in normal])
    pin('Countersink',end(-.79),end(.14),r,coal)
    pin('Locking screw',end(.13),end(.42),r*.69,mat or argent,6)
    pin('Slot',end(.42),end(.48),r*.286,steel,6)
def pipe(name,points,r,m):return g.inlay(name,points,m,r)
def ring(name,a,b,r,s,mat,k=48):
    """Bored sleeves, including the void between the upper and lower flanges."""
    v=P(*b)-P(*a);n=v.normalized()
    x=(n.cross(Z if abs(n.z)<.96 else Y)).normalized()
    y=n.cross(x)
    points=[]
    for p,rad in [(a,r),(b,r),(b,s),(a,s)]:
        points.extend(P(*p)+U*rad*(cos(j*tau/k)*x+sin(j*tau/k)*y) for j in range(k))
    faces=[]
    for i in range(4):
        for j in range(k):
            a0=i*k+j;b0=i*k+(j+1)%k
            faces.append((a0,b0,(b0+k)%(k*4),(a0+k)%(k*4)))
    return make(name,points,faces,mat,True,min(1.,.28*(r-s))*U)

def elevation():
    global g
    g.P=P;g.U=U
    cell('00 | Sun and moving caustic')
    global wind
    wind=add('Shadow source | wind down the meadow')
    wind.empty_display_type='PLAIN_AXES'
    wind.empty_display_size=.24
    for f,x in [(9469,-1.11),(9478,-.69),(9486,-.09),(9497,.39),(9502,.69)]:
        wind.location=(x,-.046*x,.127*x)
        wind.keyframe_insert('location',frame=f)
    for n,pos,size,energy,color in [
         ('Diaphanous east',(3.1,2.5,5.8),3.4,570,(1.,.81,.51)),
         ('Cold roof',(-2.,1.,3.),2.8,90,(.58,.73,1.)),
         ('Rim',(1.,-2.,3.9),1.3,570,(1.,.93,.59))]:
        l=add(n,bpy.data.lights.new(n,'AREA'));l.location=pos
        l.rotation_euler=(Vector((0,0,1.64))-Vector(pos)).to_track_quat('-Z','Y').to_euler()
        l.data.energy=energy;l.data.size=size;l.data.color=color
    bpy.context.scene.world.color=(.38,.35,.5)

def metal():
    global saffron,sienna,honey,brass,argent,copper,steel,coal,teal
    g.palette();g.palette_botany()
    def finish(m,base,mt,roughness,phys,patina=.1):
        n=Nodes.__new__(Nodes);n.tree=m.node_tree;n.y={}
        emit=next(i for i in n.tree.nodes if i.type=='EMISSION')
        out=next(i for i in n.tree.nodes if i.type=='OUTPUT_MATERIAL')
        color=emit.inputs[0].links[0].from_socket
        p=n.new('TexCoord',2);p.object=wind
        vec=p.outputs['Object']
        map0=n.new('VectorMath',3);map0.operation='DOT_PRODUCT'
        n.link(vec,map0.inputs[0]);map0.inputs[1].default_value=(.91,.43,.39)
        d=n.noise(vec,3.82,2.4,3)
        u=n.maths('MULTIPLY_ADD',map0.outputs['Value'],.457,d,4)
        r=n.ramp(u,[(0,'7d8eb9'),(.372,'97a1bf'),(.395,'d6dae8'),(.442,'ffffff'),(.54,'fff9db'),(.565,'bdaac0'),(.584,'fce3c5'),(.669,'e7cdd4'),(.697,'9292ae'),(.75,'a698b6'),(.813,'fff3c4'),(.95,'fffdf1')],5)
        # The blades of the passing canopy throw light across separate pieces.
        light=n.ramp(u,[(0.,'685f88'),(.34,'947f9d'),(.387,'ddd5e3'),(.435,'ffffff'),
                        (.516,'fff1cd'),(.54,'a68999'),(.614,'98769a'),(.69,'ffffd9'),(.81,'fff0ae'),(.92,'725c9e')],8)
        hue=n.mix(color,light,.76,9,'MULTIPLY')
        hot=n.maths('MULTIPLY_ADD',u,12.,-7.735,7)
        cool=n.maths('MULTIPLY_ADD',u,-12.,10.,7)
        passband=n.maths('MULTIPLY',n.maths('MINIMUM',n.maths('MAXIMUM',hot,0.,level=8),1.,level=9),
              n.maths('MINIMUM',n.maths('MAXIMUM',cool,0.,level=8),1.,level=9),level=10)
        hue=n.mix(hue,linear('ffe789'),n.maths('MULTIPLY',passband,.18 if mt<.51 else .11,level=11),12,'ADD')
        n.link(hue,emit.inputs[0]);emit.location=(2480,430)
        geo=n.new('NewGeometry',5).outputs['Position']
        grain=n.noise(geo,113.,2.6,6)
        coat=n.maths('MULTIPLY_ADD',grain,.17,roughness-.078,7)
        bump=n.new('Bump',8);bump.inputs['Strength'].default_value=patina;bump.inputs['Distance'].default_value=.0018
        n.link(grain,bump.inputs['Height'])
        shader=n.new('BsdfPrincipled',11)
        n.link(n.mix(linear(base),r,.66,10,'MULTIPLY'),shader.inputs['Base Color'])
        shader.inputs['Metallic'].default_value=mt
        n.link(coat,shader.inputs['Roughness']);n.link(bump.outputs[0],shader.inputs['Normal'])
        if 'Anisotropic IOR Level' in shader.inputs:shader.inputs['Anisotropic IOR Level'].default_value=.43
        s=n.new('MixShader',13);s.inputs[0].default_value=phys
        n.link(emit.outputs[0],s.inputs[1]);n.link(shader.outputs[0],s.inputs[2])
        out.location=(3430,200);n.link(s.outputs[0],out.inputs[0])
        return m
    saffron=finish(g.ochre,'ea831e',.44,.38,.39)
    sienna=finish(g.rind,'c0571b',.42,.42,.36)
    honey=finish(g.honey,'ee9c25',.37,.39,.37)
    brass=finish(g.gold,'f2b964',.79,.28,.56)
    copper=finish(g.umber,'af5533',.71,.31,.44)
    steel=finish(g.iron,'544052',.78,.27,.46)
    coal=finish(g.soot,'231831',.58,.48,.45)
    argent=finish(paint('Bright machined edges',['50425b','876374','ab8c89','d8c1b3','f5d79f','fff2cb'],ao=.68),'e4c7a8',.85,.25,.54)
    teal=g.mint
    finish(g.glass,'ba6228',.86,.28,.39)
    finish(g.crown,'fddd46',.62,.31,.38)

def kneel():
    cell('02 | Sacrum and hydropneumatic support')
    g.rib('Hip case',0,[(385,263,58,38,.58),(407,259,78,46,.62),(432,259,82,52,.68),
              (455,262,59,44,.71),(474,268,45,35,.61)],steel,3.7)
    panel('Belt | keeper',[(-52,395),(52,395),(48,425),(19,441),(-23,441),(-52,426)],317,saffron,2.6,17.,.16)
    for s in (-1,1):
        cell('03 | Kneeling '+('near' if s>0 else 'far'))
        x=74*s
        a=(x,258,434);b=(s*92,365,544);c=(s*97,214,552)
        pin('Femoral axle',(s*34,258,434),(s*108,258,434),33,steel)
        ring('Hip casing',(s*86,258,434),(s*103,258,434),42,32,honey)
        pin('Axle guard',(s*103,258,434),(s*113,258,434),29,saffron,8)
        g.limb('Thigh',a,b,[(.07,25,30,.67),(.23,44,44,.57),(.71,37,42,.5),(.91,32,28,.77)],saffron,3)
        ram('Brace',offset(a,(20*s,22,-13)),offset(b,(21*s,23,-16)),7,steel)
        pin('Knee axle',(s*61,365,544),(s*123,365,544),32,steel)
        ring('Knee support',(s*115,365,544),(s*124,365,544),31,26,copper)
        pin('Knee | seal',(s*122,365,544),(s*126,365,544),17,brass,8)
        g.rib('Knee | shoe',92*s,[(531,390,25,12,.73),(553,389,34,21,.57),
                  (576,376,39,36,.51),(582,368,39,34,.63)],honey,2)
        g.limb('Shank',b,c,[(.14,32,29,.56),(.34,35,34,.58),(.62,32,32,.76),(.92,23,26,.53)],saffron,2.1)
        pin('Ankle',offset(c,(-23,0,0)),offset(c,(23,0,0)),21,steel)
        g.rib('Raised foot',s*97,[(472,188,30,10,.82),(484,194,37,20,.59),
               (548,196,39,28,.47),(580,194,32,16,.69)],saffron,2.4)
        pin('Heel stop',(s*97,184,552),(s*97,179,552),16,steel)
        for i in range(5):
            g.limb('Tread',(s*97,173,485+i*17),(s*97,173,498+i*17),[(0,32,6,.35),(1.,33,6,.36)],steel,1.6)

def shell():
    cell('04 | Dorsal accumulator')
    g.rib('Reservoir | upright core',0,[(170,263,38,18,.8),(187,264,58,33,.55),
          (283,237,66,38,.42),(330,218,54,29,.66)],steel,2.)
    for side in (-1,1):
        pos=side*50
        g.rib('Barrel | fluted jacket',pos,[(166,265,12,15,.89),(172,263,24,26,.78),
            (192,259,28,37,.68),(281,237,26,38,.6),(319,224,24,31,.66),
            (324,221,23,29,.62)],saffron,2)
        g.rib('Rebate',pos+side*13,[(186,258,12,22,.86),(203,254,16,27,.74),
           (284,229,14,24,.69),(302,225,12,19,.63)],sienna,1.9)
        pipe('Exposed conduit',[(pos*.7,268,181),(pos*.7,226,205),(pos*.7,203,292),
                 (pos*.7,217,326),(pos*.7,261,326)],5,copper)
        pipe('Top seam',[(pos,295,180),(pos,271,170),(pos,244,175),(pos,219,219),
                 (pos,200,283)],3.6,brass)
        ram('Back jack',(side*38,216,312),(side*36,232,408),11,steel)
    cell('05 | Lumbar rack')
    pin('Spine',(0,299,314),(0,268,404),38,coal)
    for s in (-1,1):
        ram('Waist | suspension',(s*49,341,308),(s*38,292,411),12,copper)
        pipe('Low pressure return',[(s*60,322,315),(s*50,329,356),(s*51,279,382),(s*71,262,409)],4.9,steel)
    for j in range(5):
        d=317+14*j;y=296-4.6*j;w=53-3.2*j
        g.rib('Spine | floating vertebra',0,[(d,y,w,49-2*j,.69),
                (d+8,y-1,w,48-2*j,.7)],steel if j%2 else sienna,1.)
        panel('Keel',[(-22,d),(-16,d+9),(20,d+9),(23,d)],y+53-2*j,brass,1.2,12.)
    cell('06 | Rib cage')
    g.rib('Firebox',0,[(194,333,46,38,.73),(217,324,76,52,.58),(269,315,77,58,.61),
         (309,305,64,53,.6),(329,301,62,47,.57)],coal,3.)
    pin('Trunnion through frame',(-110,321,233),(110,321,233),26,steel)
    for s in (-1,1):
        pipe('Upper lip',[(0,384,222),(s*32,380,216),(s*67,348,203),(s*75,315,208)],5.,copper)
        for i in range(5):
            h=242+17*i
            pipe('Rib | outside',[(s*42,313,h-19),(s*78,276-i*2,h-11),
                 (s*(84-2*i),322-i*2,h+2),(s*(67-2*i),358-i*2,h+4),(s*29,368-i*2,h+15)],6.,copper if i==0 else steel)
        pipe('Heat pipe',[(s*21,292,190),(s*73,289,226),(s*77,291,294),(s*68,316,319)],5.5,brass)
        pipe('Breather',[(s*18,304,212),(s*73,276,236),(s*73,271,307),(s*39,262,322)],4.,steel)
        ram('Side stay',(s*82,290,254),(s*68,322,323),7.5,copper)
    pin('Collar seat',(0,334,196),(0,327,214),42,steel)
    ring('Collar | inner exposed woodruff',(0,340,191),(0,338,200),29,21,copper)
    ring('Collar | pressed gold seat',(0,340,196),(0,336,202),43,31.,honey)
    g.head()
    for p in bpy.data.collections['01 | Helmet and neck'].objects:
        if not p.name.startswith(('Neck','Collar')):p.location.z+=13*U
    for s in (-1,1):
        ram('Head | extensor',(s*21,356,196),(s*16,366,165),4.4,steel)
        pipe('Neck | control',[(s*23,332,198),(s*24,330,176),(s*20,345,157)],3.3,copper)
        bolt((s*31,395,114),1.78)
    cell('07 | Stamped breast plates, flash edging')
    def plate(n,pts,y,m,b=1.,t=6,r=.25,side=0.):
        panel(n,pts,y,m,b,t,r,side)
    shape=[(-76,224),(-49,205),(16,205),(60,210),(83,227),(81,257),
           (61,293),(32,321),(-16,325),(-58,305),(-78,266)]
    plate('Fold | undercoat',shape,393,steel,2,23,.24)
    plate('Mantle | pressed one side',[(-31,205),(19,205),(54,210),(72,222),
           (61,247),(40,255),(36,275),(4,307),(-17,300),(-34,276)],401,saffron,2.4,10,.24)
    plate('Return | brass reveal',[(2,309),(38,275),(42,256),(65,247),(75,225),
              (81,232),(78,258),(55,291),(28,316),(14,319)],398,honey,1.25,7,.24)
    plate('Hatch | gasket',[(-76,226),(-48,205),(-34,205),(-38,278),(-61,294),(-76,264)],397,copper,1.3,5,.24)
    plate('Hatch | removable',[(-72,227),(-48,209),(-38,209),(-42,276),(-59,288),(-72,263)],401,sienna,1.5,7,.24)
    plate('Inspection key',[(-71,235),(-54,230),(-54,254),(-71,260)],405,coal,1.2,7,.24)
    plate('Inspection key | folded end',[(-69,238),(-57,234),(-57,249),(-69,254)],409,argent,.84,5,.24)
    plate('Drain', [(-26,295),(-9,302),(5,316),(-16,321),(-43,310),(-58,298),(-43,286)],399,brass,1.3,8,.24)
    for x,d in [(-48,217),(-47,270),(-62,262),(53,220),(62,253),(23,303),(-24,302),(-17,218)]:
        bolt((x,401-(d-221)*.24,d),2.36,(0,1,.24))
    for i in range(4):
        d=218+i*4.9
        plate('Louvre',[(25,d),(43,d+1),(42,d+3.6),(24,d+2.6)],402.7,copper,.45,3.,.24)
        pin('Louvre | polished lip',(25,403-(d-221)*.24,d+.2),(43,402.8-(d-221)*.24,d+1.),.59,brass)
    for s in (-1,1):
        polygon('Cheek | swept bevel',[(s*76,393,223),(s*90,348,223),(s*85,343,261),(s*72,381,261)],
              (0,-11,0),saffron,1.7)
        polygon('Cheek | suspended end',[(s*72,381,265),(s*85,339,265),(s*67,332,307),(s*51,369,307)],
              (0,-13,0),sienna,1.5)
        pin('Hinge',(s*72,381,264),(s*85,341,264),3.1,brass)
        bolt((s*72,383,264),2.2)
        polygon('Clavicle | triangular rebate',[(s*18,396,206),(s*60,390,210),
             (s*78,350,215),(s*46,309,203),(s*29,325,200)],(0,0,10),honey,1.6)
        for i in range(4):
            x=18+10*i
            pin('Strake',(s*x,389,206+i),(s*(x+6),373,204+i),1.1,brass)

def service():
    cell('11 | Hatches, loaded collar and feed')
    def surface(title,pts,y,m,b=.63):
        panel(title,pts,y,m,b,4,.24)
    surface('Chest | radiator gasket',[(-28,238),(-14,228),(13,228),(15,261),(-16,285),(-29,273)],403,steel)
    surface('Chest | return',[(-25,239),(-14,231),(10,231),(11,259),(-16,280),(-25,271)],406,copper)
    for j in range(7):
        v=235+j*4.9
        l=-13-min(j,3)*2.7;r=6-max(0,j-4)*6
        surface('Radiator | internal void',[(l,v),(r,v),(r,v+3.7),(l,v+3.7)],407,coal,.27)
        surface('Radiator | spun vane',[(l,v),(r,v),(r,v+.93),(l,v+.93)],408,argent,.21)
    surface('Chest | top cheek',[(-32,207),(17,207),(14,220),(-13,221),(-29,230)],403.5,honey)
    surface('Chest | flange',[(-27,211),(-14,211),(-17,218),(-28,220)],405.1,sienna,.31)
    for j in range(3):bolt((-24+j*3,409.,214),.91)
    for s in (-1,1):
        # Tie rods brace the suspension fork rather than running to the outer shell.
        x=s*119
        polygon('Shoulder | dark rabbet',[(x-29,358,219),(x+29,358,219),
             (x+27,357,224),(x-27,357,224)],(0,-8,0),steel,.68)
        for v in (-1,1):
            a=(x+19*v,352,229);b=(x+9*v,338,268)
            ram('Fork | cheek stay',a,b,3.6,copper)
            bolt((x+19*v,354,228),2.36)
            bolt((x+11*v,352,249),1.7)
            pin('High polish packing',(x+13*v,330,257),(x+18*v,321,282),3.1,argent)
        ring('Fork | flexure',(x,356,233),(x,366,233),12,7.,steel,24)
        ring('Fork | lip',(x,365,233),(x,367,233),11.8,10.2,brass)
        for j in range(3):
            u=(s*(94+j*4),325,231)
            pipe('Neck | torque ribbon',[(s*26,342+j*5,188),(s*31,355+j*4,192),
               (s*61,359+j*3,198),(s*82,335+j,205),u],1.78,steel if j!=2 else copper)
        for j in range(6):
            d=255+j*3.1
            pin('Elbow | gaiter',(x,343-1.08*(d-252)/2,d),(x,342-1.08*(d-252)/2,d+1.54),11,steel if j!=5 else brass)
        bolt((s*25,384,163),1.98)
        pipe('Temple | tension cord',[(s*26,378,162),(s*28,375,153),(s*36,389,135)],2.,steel)
    cell('12 | Caliper and exposed lines')
    pipe('Hatch | operating arm',[(-67,396,245),(-71,405,245),(-76,409,258),(-70,401,271),
             (-51,396,277),(-50,383,277)],2.4,steel)
    for x,y,d in [(-68,399,245),(-50,390,277)]:
        pin('Operating arm | return',(x,y-7,d),(x,y+2,d),4.25,copper)
        ring('Operating arm | keeper',(x,y,d),(x,y+2,d),4.55,2.7,brass)
    for x,d in [(-65,241),(-61,247)]:bolt((x,409-(d-221)*.24,d),1.6)
    for i in range(3):
        d=284+i*4
        pin('Hatch | hinge',(-61,391,d),(-52,391,d-6),2.5,copper if i==0 else brass)

def hands(standing=False):
    # The far hand inclines inward to carry the weight; the near thumb
    # and first finger lie either side of the gathered stems.
    base=64 if standing else 30
    for s in (-1,1):
        cell('08 | Suspension '+str(s))
        x=s*119
        shoulder=(x,316,232);elbow=(s*124,282,326)
        wrist=(base+s*32,429-9*(s<0),291+6*(s<0))
        if standing:
            wrist=(base+16,431,350) if s>0 else (base-65,409,363)
        pin('Upper trunnion',(s*71,316,232),(s*148,316,232),29,steel)
        ring('Thrust bearing',(s*89,316,232),(s*101,316,232),35,27,argent)
        ring('Sleeve',(s*103,316,232),(s*130,316,232),34,28,copper)
        ring('Sleeve | flange',(s*126,316,232),(s*146,316,232),35,26,steel)
        pin('Keyed cap',(s*144,316,232),(s*151,316,232),24,sienna,10)
        bolt((s*151,316,232),8.6,(s,0,0))
        for j in range(6):
            a=j*tau/6
            bolt((s*146,316+30*cos(a),232+30*sin(a)),2.6,(s,0,0))
        g.rib('Shoulder | crown',x,[(186,316,13,18,.86),(190,316,26,32,.84),
             (208,316,38,43,.71),(220,316,38,44,.69)],saffron,1.9,20)
        for y in (280,358):
            g.limb('Clevis | overhead', (x,y,214),(x,y-9,257),[(0,28,6,.54),(.48,26,8,.49),(1,12,7,.5)],honey,1.51,12)
            pin('Clevis | axle',(x,y-11,233),(x,y+9,233),8,steel)
            bolt((x,y+8,233),5.)
        panel('Ear | collar seam',[(x-22,209),(x+14,209),(x+21,215),(x-24,215)],359,brass,.76,4)
        for u in [-14,12]:bolt((x+u,360,213),2.)
        pin('Radius | internal',shoulder,elbow,16,steel)
        for h in (-1,1):
            a=offset(shoulder,(h*19,0,6));b=offset(elbow,(h*21,0,-2))
            g.limb('Yoke | suspension fork',a,b,[(.04,7.3,22,.7),(.25,6.8,18,.53),
               (.62,5.1,16,.42),(.78,6.,20,.52),(.96,8.,23,.56)],saffron,1.45,16)
        ram('Oleopneumatic strut',(x,342,252),(s*124,304,322),10,steel)
        ram('Lock',(x,288,243),(s*124,259,328),8,sienna)
        for j in range(2):
            u=s*(32+j*6)
            pipe('Braid',[(x,287-5*j,240),(x+u,267,259),(x+u,249,301),
                          (s*124+u*.81,269,317)],3.3 if not j else 2.7,steel if j else copper)
        cell('09 | Elbow and forearm '+str(s))
        ex=elbow[0]
        pin('Gudgeon',(ex-34,282,326),(ex+34,282,326),26,coal)
        ring('Pivot',(ex+s*26,282,326),(ex+s*35,282,326),29,22,honey)
        ring('Pivot | inner',(ex+s*29,282,326),(ex+s*36,282,326),18,12,brass)
        bolt((ex+s*33,282,326),8,(s,0,0))
        for u in (-1,1):
            bolt((ex+s*35,282+u*25,326),2.21,(s,0,0))
        pin('Forearm | bearing',elbow,wrist,17.6,steel)
        def cuff(n,t1,t2,w,mat):
            g.limb(n,elbow,wrist,[(t1,w,w*.941,.7),(t2,w,w*.941,.7)],mat,1.12,20)
        cuff('Elbow stock',.06,.245,24.7,copper)
        cuff('Lip',.218,.254,25.32,brass)
        cuff('Elbow | gap',.254,.291,21,coal)
        g.limb('Forearm | faceted casting',elbow,wrist,[(.296,26,25,.43),(.35,27,26,.37),
           (.65,25,24,.38),(.787,21,21,.6)],saffron,1.94,16)
        for q in (-1,1):
            p=offset(between(elbow,wrist,.29),(24*q,0,0))
            r=offset(between(elbow,wrist,.8),(20*q,0,0))
            ram('Forearm | rail',p,r,5.,steel)
        a=offset(between(elbow,wrist,.33),(0,0,-25))
        b=offset(between(elbow,wrist,.78),(0,0,-21))
        g.limb('Radial cover',a,b,[(0.,15,3,.56),(.3,15,3,.54),(.99,11,2,.52)],honey,1.)
        def outward(t,amt=0):
            z=amt*.21
            return offset(between(elbow,wrist,t),(amt*(-.79 if s<0 else .91),amt*(.68 if s<0 else .44),z))
        for l,m in [(.311,steel),(.341,honey),(.594,sienna),(.704,brass)]:cuff('Raised return',l,l+.018,28.6 if l<.35 else 26.6,m)
        a=outward(.378,27.1);b=outward(.669,25.2)
        g.limb('Pressure transducer',a,b,[(0.,5.7,13,.37),(.84,5.7,14,.39),(1.,4.,10,.57)],copper,1.53,12)
        ram('Caliper',outward(.39,33),outward(.662,32),4.8,steel)
        for j in range(3):
            pin('Packing',between(elbow,wrist,.788+j*.016),between(elbow,wrist,.799+j*.016),20,steel)
        cuff('Cap',.76,.804,23.7,brass)
        ring('Ball race',between(elbow,wrist,.834),between(elbow,wrist,.946),22.8,15.4,steel)
        ring('Ball race | polished lip',between(elbow,wrist,.878),between(elbow,wrist,.904),23.3,18.9,argent)
        pin('Carpal',between(elbow,wrist,.91),between(elbow,wrist,1.085),14.9,copper)
        if standing:continue
        cell('10 | Articulated palm '+str(s))
        hand=base+21.2*s
        p=(hand,456,290+3*(s<0))
        def pt(dx,y,d):return(hand+dx*s,y,d-13+(3 if s<0 else 0))
        g.limb('Heel of palm',wrist,p,[(0,16,12,.62),(.44,20,13,.52),(1.25,21,10,.49)],steel,2.,16)
        for i in range(4):
            dx=15-i*10.1
            length=[463,468,469,465][i]
            u=pt(dx,447,304)
            v=pt(dx,length,307-i*.93)
            w=pt(dx-1,length+12,298-i*.71)
            end=pt(dx-3,length+11,286+2*abs(i-1))
            for j,(a,b) in enumerate(((u,v),(v,w),(w,end))):
                g.limb('Phalanx '+str(i+1),a,b,[(0.,3.8,5.,.61),(.25,4.66,5.9,.42),
                      (.77,4.64,5.43,.48),(1.,3.9,4.4,.71)],steel if j==2 else copper,1.12,12)
                pin('Interphalangeal',offset(a,(-4.94,0,0)),offset(a,(4.94,0,0)),4.22,coal)
                pin('Joint | bronze bearing',offset(a,(s*4.67,0,0)),offset(a,(s*5.2,0,0)),2.46,brass)
                if j==2:
                    polygon('Silver nail',[(b[0]+t,b[1]+7.05,b[2]+e) for t,e in [(-3,2),(3,2),(3,7),(1,8),(-3,8)]],(0,-4,0),argent,.46)
                    bolt((a[0],a[1]+5.,a[2]+.53),1.12)
        for i,(a,b) in enumerate([(pt(10,433,305),pt(19,447,287)),(pt(19,447,287),pt(11,458,275))]):
            pin('Opposable | pin',offset(a,(-6,0,0)),offset(a,(6,0,0)),7,brass)
            g.limb('Thumb',a,b,[(0,6,7,.66),(.55,8.,8.,.73),(1,6.,6.,.71)],steel,1.)
    if standing:return
    g.bunch()
    M=Matrix.Translation(P(base,457,279))@Matrix.Scale(.641,4)@Matrix.Translation(-P(63,456,346))
    for ob in bpy.data.collections['08 | Bouquet | stems run through the two palms'].objects:
        ob.matrix_world=M

def build(tag,field=False,prod=False):
    sc=scene('The last delivery | on both knees',1920,1080,5 if prod else 3)
    sc.cycles.use_denoising=True
    sc.cycles.denoiser='OPENIMAGEDENOISE'
    sc.cycles.use_animated_seed=False
    sc.render.use_persistent_data=True
    sc.frame_start=9469;sc.frame_end=9502
    elevation();metal();kneel();shell();hands();service()
    cell('00 | Cameras')
    side=camera('Elevation | 1 unit = 1m',(4.,.39,1.29),(0.,.39,1.29),ortho=3.06)
    eyes=camera('Eyes | 155 cm',(0.,2.34,1.55),(0.,0,1.55),lens=28.8,shift=.074)
    sc.frame_set(9483)
    sc.camera=eyes
    if not prod or '--side' in sys.argv:snap(sc,side,REV/(tag+'A.png'),960,944)
    sc.camera=eyes
    sc.render.resolution_x=1920
    sc.render.resolution_y=1080
    if field:
        garden.stonework();garden.white_field();garden.sky()
        import zephyr
        zephyr.gust()
        sc.frame_set(9483)
        for ob in bpy.data.collections['23 | Birch and trailing ivy'].objects:
            if ob.name.startswith(('Crown wash','Twig','Birch')):ob.location.x+=.42
    sc.render.filepath=str(WORK/tag/'####.png')
    if prod:save(OUT/(tag+'.blend'))
    if '--build' in sys.argv:return
    snap(sc,eyes,REV/(tag+'B.png'),1920,1080)

if __name__=='__main__':build(sys.argv[1],'--field' in sys.argv,'--save' in sys.argv)


