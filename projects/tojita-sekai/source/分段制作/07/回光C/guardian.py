"""Sculpture of the messenger, measured against the levelled sleeve art.
(x, y, d) = lateral, forward, down in the 646-pixel elevation.
Geometry is built in metres, not on a background card.
"""
from stage import *

U=1.9/646
X=Vector((1,0,0))
Y=Vector((0,1,0))
Z=Vector((0,0,1))
def P(x,y,d):return Vector((x,y-260,720-d))*U
def qpow(x,k):return (-1 if x<0 else 1)*abs(x)**k

def palette():
    global ochre,honey,crown,rind,iron,umber,gold,soot,glass,mint
    ochre=paint('Pollen | warm enamel',['463066','985043','bb5e26','e99120','ffd145','fff4a2'],ao=.57,rim=.24)
    honey=paint('Sunlit metal | pale gold',['53355f','99483c','ce732a','f8aa27','ffe139','fff798'],ao=.54,rim=.19)
    crown=paint('Sulphur | crown edge',['965a46','c87a39','ef9e21','ffe431','fff37d','fffab2'],ao=.32,rim=.4)
    rind=paint('Sienna | returned lips',['623a5d','884051','af5429','da7522','ec982a','ffce5c'],ao=.54,rim=.12)
    iron=paint('Chassis | blued iron',['29213f','433050','513e60','805566','be896e','fdbe7a'],ao=.63,rim=.074)
    umber=paint('Copper | hand face',['412541','763849','964933','c66b36','de874b','ffbe50'],ao=.5,rim=.092)
    gold=paint('Worn brass',['8b5363','b56f45','b97b54','e8b162','ffd488','fff9a3'],ao=.59,rim=.26)
    soot=paint('Joint recess',['221830','31213a','39304d','543c4a','69434f','ca786b'],ao=.57)
    glass=paint('Bronze | vision plate',['43293b','673849','884034','ac5c32','d58037','edaa5e'],ao=.52,rim=.067)
    mint=paint('Oxide | turquoise',['314961','287071','499686','67cb97','97f0bc','b9ffd9'],ao=.23)

def solid(name,rings,mat,bevel=0.,sm=True,cap=True):
    n=len(rings[0]); l=n*(len(rings)-1)
    faces=[]
    for i in range(len(rings)-1):
        for j in range(n):
            k=i*n+j
            h=i*n+(j+1)%n
            faces.append((k,k+n,h+n,h))
    if cap:faces.extend([tuple(range(n)),tuple(range(l+n-1,l-1,-1))])
    return make(name,[p for row in rings for p in row],faces,mat,sm,bevel*U)

def rib(n,cx,levels,mat,bevel=1.2,N=48):
    rings=[]
    for d,y,rx,ry,k in levels:
        rings.append([P(cx+rx*qpow(cos(j*tau/N),k),y+ry*qpow(sin(j*tau/N),k),d) for j in range(N)])
    return solid(n,rings,mat,bevel)

def limb(n,A,B,keys,mat,bevel=1.,N=32):
    p=P(*A);q=P(*B)
    delta=q-p
    axis=delta.normalized()
    c=X if abs(X.dot(axis))<.95 else Y
    v=c.cross(axis).normalized()
    u=axis.cross(v)
    loops=[]
    for t,w,h,k in keys:
        center=p+t*delta
        loops.append([center+U*(w*qpow(cos(j*tau/N),k)*u+h*qpow(sin(j*tau/N),k)*v) for j in range(N)])
    return solid(n,loops,mat,bevel)

def tube(n,a,b,r,mat,r2=None,bevel=1.):
    s=r2 or r
    return limb(n,a,b,[(0,r,r,1.),(1,s,s,1.)],mat,bevel,32)

def inlay(n,path,mat,r=1.,closed=False):
    return rod(n,[P(*v) for v in path],U*r,mat,closed=closed)

def pivot(label,cx,y,d,rad,width,side,brass=None):
    def axis(a,b,r,m,n):
        return tube(label+' | '+n,(cx+side*a,y,d),(cx+side*b,y,d),r,m,bevel=min(r*.15,1.4))
    axis(-width,width,rad,iron,'bearing')
    if label!='Elbow':
        if label in ('Knee','Hip'):
            axis(width-1,width+2,rad*.9,umber,'interior')
            a=(cx+side*width,y-3,d-rad*.81)
            b=(cx+side*width,y+5,d+rad*.89)
            limb(label+' | outer casting',a,b,
                 [(.0,5.,rad*.52,.72),(.41,7.,rad*.82,.66),(.83,6.,rad*.68,.72),(1.,4.,rad*.47,.74)],ochre if label=='Hip' else gold,1.8)
        return
    axis(width-1,width+2,rad*.88,rind,'bezel')
    axis(width+1,width+3,rad*.77,soot,'bushing')
    axis(width+2,width+4,rad*.59,brass or gold,'brazing')
    axis(width+3,width+5,rad*.42,iron,'pivot')
    axis(width+4,width+6,rad*.19,umber,'core')

def head():
    group('01 | Helmet and neck')
    tube('Neck | flexible seat',(0,339,209),(0,351,162),17,iron)
    for t in (175,185,193):
        tube('Collar | silicone',(0,342+(190-t)*.25,t+4),(0,343+(190-t)*.25,t),19.4,soot)
    rib('Cap | short pear shell',0,[(74,360,7,10,1),(77,359,21,25,1),(82,358,33,32,1),
         (91,356,42,40,1),(106,353,47,47,.94),(126,351,49,47,.85),(148,348,46,44,.83),
         (165,346,37,38,.72),(179,347,24,26,.77),(182,350,19,18,.8)],iron,1.)
    rib('Helmet | rolled meridian',0,[(73,358,11,9,1),(75,359,21,19,1),(80,360,32,29,1),
        (89,359,40,38,.92),(102,358,47,45,.85),(109,356,48,47,.82),(113,355,47,46,.86)],honey,1.1)
    # The rear armature rises over the crown. Its lip is independent of the face.
    rib('Nape | rear pressing',0,[(83,348,22,18,1),(92,342,30,24,1),(110,333,40,25,.95),
        (125,327,43,24,.87),(148,324,42,21,.72),(164,326,35,17,.68),(169,330,26,13,.58)],ochre,2)
    rib('Jaw | lower plate',0,[(149,370,39,24,.62),(167,367,35,23,.67),(187,367,27,17,.55),(193,369,24,13,.46)],umber,2.1)
    # Tapered faceplate: neither a display nor two luminous eyes.
    rib('Mask | inner shadow',0,[(112,385,40,13,.43),(129,383,42,16,.45),
        (150,381,38,15,.44),(174,372,29,16,.44),(185,370,25,12,.44)],soot,1.2)
    rib('Mask | satin folded brass',0,[(118,392,37,10,.51),(128,392,38,12,.49),
        (148,387,36,13,.49),(173,378,28,11,.48),(183,373,23,10,.53)],glass,1.6)
    for s in (-1,1):
        x=s*37
        rib('Temple | hinge housing',x,[(97,352,7,15,.96),(105,349,12,24,.78),
            (122,345,16,28,.61),(144,341,15,26,.54),(159,338,11,20,.63),
            (167,341,7,15,.55)],rind,2)
        inlay('Cap | arch',[(s*15,383,83),(s*30,356,83),(s*42,326,105),(s*44,314,137),
                 (s*42,314,151)],crown,4.2)
        inlay('Earpiece | bevel',[(s*45,360,111),(s*50,341,115),(s*48,328,141),(s*46,331,155)],ochre,6.)
        inlay('Temple | return',[(s*39,379,117),(s*41,374,145),(s*32,359,168)],iron,2.3)
        tube('Temple | hinge',(s*44,354,125),(s*51,354,125),7.7,gold)
        tube('Temple | key',(s*51,354,125),(s*53,354,125),4.,iron)
        inlay('Cap | break',[(s*42,379,100),(s*36,374,91),(s*29,355,81),(s*26,339,85)],rind,1.15)
        inlay('Cap | visor lip',[(s*45,376,115),(s*37,394,112),(s*21,403,111),(0,405,111)],ochre,2.7)
        inlay('Mask | turn',[(s*35,398,126),(s*33,395,144),(s*24,384,172)],umber,1.7)
    inlay('Crown | verdigris',[(19,348,77),(5,353,74),(-8,353,74)],mint,2.1)

def trunk():
    group('02 | Ribcage and lumbar')
    rib('Chest | rounded upper hull',0,[(193,330,39,34,.96),(200,326,63,45,.85),
        (211,323,78,51,.69),(234,318,84,57,.66),(258,314,87,60,.72),
        (284,308,81,66,.81),(309,302,71,62,.75),(320,299,66,58,.63)],ochre,2)
    rib('Collar | flared rim',0,[(192,332,34,25,.86),(197,331,45,34,.83),
        (203,327,55,40,.81)],gold,1.)
    for s in (-1,1):
        inlay('Chest | seam',[(s*65,350,251),(s*52,363,268),(s*45,368,277),
             (s*34,361,302),(s*30,356,319)],rind,1.9)
        inlay('Chest | lower hem',[(0,358,318),(s*31,354,317),(s*56,337,316),(s*69,310,316)],honey,2.6)
        if s<0:
            inlay('Access | routed seam',[(-57,341,208),(-46,361,224),(-51,364,246),(-63,351,260),(-70,341,278)],umber,1.4)
            limb('Latch',(-53,360,219),(-47,369,238),[(0,7,5,.64),(1,7,5,.54)],iron,1.1)
            limb('Latch | face',(-53,365,223),(-50,371,232),[(0,5,2,.32),(1,5,2,.32)],gold,1.2)
        else:
            inlay('Plate | overlap',[(72,330,215),(78,338,239),(72,351,262),(75,342,282)],honey,2.)
        tube('Shoulder | coupling',(s*68,305,234),(s*100,305,234),29,iron)
    rib('Waist | articulation',0,[(312,294,57,51,.64),(341,286,51,43,.6),
        (361,277,48,41,.65),(402,264,38,32,.74)],iron,1.7)
    for j in range(5):
        h=319+j*11;y=298-3.8*j
        rib('Abdomen | overlap',0,[(h,y,61-3*j,55-3.4*j,.65),(h+7,y-1,60-3*j,53-3.4*j,.65)],
            (rind,umber,ochre,iron,umber)[j],1.4)
    rib('Pelvis | belt',0,[(382,267,48,39,.67),(392,265,55,45,.67),
        (405,262,63,47,.72),(430,258,62,42,.69),(449,260,43,30,.52)],ochre,2.8)
    rib('Pelvis | belt upper trim',0,[(384,267,50,40,.67),(394,264,53,44,.67)],honey)
    group('03 | Dorsal case')
    rib('Pack | mounting block',0,[(196,257,49,24,.48),(224,248,58,23,.52),
        (299,231,53,25,.42),(321,225,46,24,.48)],iron,3)
    rib('Pack | frame',0,[(179,245,36,18,.77),(184,244,53,25,.68),(194,240,62,34,.58),
         (218,236,65,37,.48),(291,212,62,32,.45),(316,210,57,28,.54),(327,211,48,22,.53)],honey,3.8)
    rib('Pack | recess',0,[(195,237,58,28,.61),(208,233,67,28,.63),
         (286,212,64,24,.55),(312,210,61,21,.52)],umber,2.8)
    for s in (-1,1):
        inlay('Pack | rolled edge',[(s*59,251,197),(s*59,225,200),(s*63,211,231),
               (s*64,197,281),(s*61,196,305)],crown,6)
        tube('Pack | clasp',(s*56,219,269),(s*70,219,269),9,iron)

def legs():
    for s in (-1,1):
        group(('04 | Leg R' if s>0 else '05 | Leg L'))
        x=49*s
        pivot('Hip',x,259,436,37,34,s)
        limb('Hip | plate',(x,256,403),(x,269,466),[(0,20,26,.79),(.15,35,34,.7),(.5,37,42,.63),(.91,33,33,.72),(1,27,26,.7)],ochre,3)
        a=(x,259,437);b=(s*52,301,561);c=(s*57,241,679)
        tube('Leg | upper shaft',a,b,27,iron)
        limb('Leg | femur',a,b,[(.17,28,36,.68),(.3,38,43,.69),(.74,36,38,.62),
              (.85,32,32,.69),(.93,28,29,.7)],honey,3.1)
        inlay('Leg | seam',[(s*83,264,459),(s*88,288,509),(s*84,302,535)],rind,1.8)
        pivot('Knee',b[0],b[1],b[2],32,34,s,ochre)
        limb('Patella', (s*52,315,534),(s*52,321,585),
             [(0,28,12,.56),(.14,33,20,.58),(.62,29,23,.61),(1,21,10,.67)],ochre,2.4)
        tube('Tibia | piston',b,c,21,iron)
        limb('Shin | rolled plate',b,c,[(.13,34,35,.81),(.28,36,37,.68),(.85,29,29,.57),
             (.97,27,28,.62)],ochre,2.6)
        limb('Shin | cuff',b,c,[(.8,31,31,.61),(.88,30,30,.58)],gold,2.)
        inlay('Shin | light return',[(s*83,288,591),(s*87,264,621),(s*86,242,655)],honey,2.7)
        pivot('Ankle',c[0],c[1],c[2],23,24,s)
        foot=s*59
        rib('Sole',foot,[(703,257,38,64,.46),(717,257,39,64,.47),(720,257,37,61,.49)],iron,2.2)
        rib('Sabot',foot,[(673,243,22,32,.73),(679,248,33,42,.63),
                (693,259,37,58,.58),(706,257,39,65,.46),(711,257,39,64,.47)],ochre,2.5)
        inlay('Toe | flex seam',[(foot-34,285,702),(foot,287,684),(foot+34,285,702)],rind,1.8)

def arms():
    for s in (-1,1):
        group('06 | Arm R | wrist' if s>0 else '07 | Arm L | wrist')
        x=107*s
        pivot('Upper arm',x,302,237,27,24,s)
        limb('Shoulder | cap',(x,313,204),(x,297,263),[(0,11,13,1.),(.12,25,25,.98),
            (.39,33,36,.91),(.74,36,35,.84),(1,33,30,.72)],ochre,2.2)
        limb('Shoulder | rolled return',(x,313,204),(x,297,263),
            [(.84,33,33,.84),(.92,33,32,.83)],gold)
        a=(x,301,243);b=(s*113,278,331)
        tube('Humerus | dark',a,b,20,iron)
        limb('Humerus | cuff',a,b,[(.24,24,25,.63),(.33,25,26,.69),(.72,22,23,.63),(.83,21,22,.65)],honey,1.7)
        pivot('Elbow',b[0],b[1],b[2],27,31,s)
        c=(s*37+63,425,349)
        tube('Ulna | brace',b,c,18,iron)
        limb('Forearm | sleeve',b,c,[(.07,23,22,.84),(.25,28,28,.7),(.54,30,28,.68),
                (.87,26,25,.65),(.96,21,19,.8)],ochre,2.4)
        limb('Forearm | fold',b,c,[(.37,30,29,.72),(.40,30,29,.72)],rind)
        limb('Forearm | gold',b,c,[(.4,30,29,.72),(.42,30,29,.72)],honey)
        limb('Cuff',b,c,[(.89,26,24,.69),(.93,24,22,.73)],gold)
        limb('Wrist | taper',b,c,[(.94,19,18,.65),(1.1,17,17,.74)],iron,1.3)
        hand=63+20*s
        limb('Palm',(63+30*s,426,346),(hand,464,351),[(0,16,14,.64),(.7,21,17,.57),(1,20,14,.54)],iron,2)
        for i in range(4):
            x0=hand+s*(15-i*10)
            length=[452,461,466,465][i]
            a1=(x0,441,353);b1=(x0,length,357)
            c1=(x0-s*6,length+12,345);d1=(x0-s*13,length+10,333)
            for l,(u,v) in enumerate(((a1,b1),(b1,c1),(c1,d1))):
                limb('Hand | digit '+str(i+1),u,v,[(0.,4.1,4.4,.64),(.2,5.8,5.7,.65),
                 (.84,5.9,5.6,.73),(1,4.8,4.8,.72)],umber if l<1 else iron,1.5,N=12)
        tube('Thumb | pad',(hand+s*9,437,344),(hand+s*6,444,326),8,umber)
        tube('Thumb | last',(hand+s*6,444,326),(hand-s*3,455,320),7,iron,5)

def palette_botany():
    global blooms,leaves
    blooms=[paint('Cosmos | '+name,colors,ao=.28,rim=.15) for name,colors in [
        ('shell',['a33865','e74765','ff7678','ffa082','ffb491','ffe5a6']),
        ('pink',['aa5284','dc5687','f58a97','ffbdc8','ffd1d9','fff2da']),
        ('ivory',['8586bb','b9b1d2','f9eae6','fffbea','fffef1','ffffff']),
        ('sun',['ca6040','e7872b','fcaf30','ffde43','fff690','fffcda']),
        ('tangerine',['af4850','db6140','ff7138','ff9052','ffc274','ffdf9c'])]]
    leaves=[paint('Frond | '+name,colors,ao=.33) for name,colors in [
        ('ash',['1d4351','336468','458577','63b387','91d598','dbf883']),
        ('lime',['344654','448864','70a557','afcf62','d8ea60','f1ffab'])]]

class Brush:
    def __init__(self):
        self.p=[]; self.f=[]
    def leaf(self,a,b,side,width,up,arch=0.,sway=0.,cols=5,rows=8):
        o=len(self.p)
        for j in range(rows):
            t=j/(rows-1)
            for i in range(cols):
                s=2*i/(cols-1)-1
                w=sin(t*pi)**.54
                v=a.lerp(b,t)+side*(width*s*(.04+w)*(.71+.57*t)+sway*w)
                v+=up*(arch*w+width*(.32*abs(s)*w-.21*s*s*t*t))
                self.p.append(tuple(v))
                if i and j:
                    k=o+j*cols+i
                    self.f.append((k-cols-1,k-cols,k,k-1))
    def ball(self,p,r,N=8):
        start=len(self.p)
        for j in range(6):
            a=(j/5-.5)*pi
            for i in range(N):
                self.p.append(p+r*Vector((cos(tau*i/N)*cos(a),sin(tau*i/N)*cos(a),sin(a))))
                if j:
                    k=start+j*N+i;h=k+1 if i<N-1 else k+1-N
                    self.f.append((k-N,h-N,h,k))
    def finish(self,name,mat):
        if self.f:return make(name,self.p,self.f,mat,True)
    
def bunch():
    group('08 | Bouquet | stems run through the two palms')
    gen=Random(9327)
    leaf=[Brush() for _ in leaves];brush=[Brush() for _ in blooms]
    a=P(63,456,363)
    centers=[(-8,475,298,15,0),(18,479,298,12,2),(3,490,314,10,4),(43,472,306,11,3),
             (-26,464,311,11,1),(14,445,274,15,1),(-23,447,275,10,4),(36,447,284,14,4),
             (50,455,294,9,2),(-2,455,279,9,3),(-34,473,293,8,0),(33,493,319,9,1)]
    for i in range(24):
        centers.append((gen.uniform(-39,60),gen.uniform(423,499),gen.uniform(271,315),gen.uniform(4.9,8.3),gen.choice([0,2,2,3,4])))
    for i,(x,y,d,r,k) in enumerate(centers):
        b=P(.88*x+56.,.87*y+61.,d+3.*(i>12))
        if k!=2:r*=1.24
        p=a.lerp(b,.32)
        rod('Stem', [a,p.lerp(a,.2),a.lerp(b,.67)-Z*.03,b],U*gen.uniform(.52,1.11),leaves[i%2])
        for j in range(3):
            v=gen.random()*tau
            start=p.lerp(b,gen.uniform(.07,.47))
            q=X*cos(v)+Y*sin(v)
            end=start+q*(gen.uniform(13,36)*U)+Z*gen.uniform(-12,19)*U
            leaf[j%2].leaf(start,end,Z.cross(q),U*gen.uniform(2.4,7.3),Z,U*gen.uniform(4,11))
        norm=(Vector(((x-9)*.024,.69+.024*(y-445),gen.uniform(.48,1.07)))).normalized()
        side=norm.cross(Z).normalized();up=norm.cross(side)
        N=gen.randint(6,10)
        for j in range(N):
            v=(j+gen.uniform(-.06,.06))*tau/N
            q=side*cos(v)+up*sin(v)
            brush[k].leaf(b,b+(q+norm*gen.uniform(.08,.55))*U*r*gen.uniform(.91,1.13),norm.cross(q),
                   r*U*gen.uniform(.236,.42),norm,-.14*r*U,.078*r*U)
        brush[3 if k!=3 else 4].ball(b+norm*r*U*.1,r*U*.26)
        for j in range(11):
            v=gen.random()*tau
            brush[3 if j%3 else 2].ball(b+norm*U*r*.3+U*r*.21*(side*cos(v)+up*sin(v)),r*U*.047,4)
    for b,m in zip(leaf+brush,leaves+blooms):b.finish('Bunch | '+m.name,m)

def plant_cameras():
    group('00 | Eyes')
    a=camera('A | level study | orthographic',(3.43,.508,.954),(0,.508,.954),ortho=2.55)
    b=camera('B | her eyes | no roll',(0,2.19,1.57),(0,0,1.57),lens=21.6,shift=-.106)
    return a,b

def construct():
    palette();palette_botany()
    trunk();legs();head();arms();bunch()

if __name__=='__main__':
    tag=sys.argv[1]
    sc=scene('Messenger',1280,720,4)
    construct()
    a,b=plant_cameras()
    snap(sc,a,REV/(tag+'A.png'),924,826)
    snap(sc,b,REV/(tag+'B.png'),1440,810)


