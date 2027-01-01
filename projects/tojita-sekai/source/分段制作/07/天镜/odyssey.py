"""The loom is a single sculpted ribbon. The camera tracks its edge, not the beat."""
from passage import *

def reed(s,f,x,y,w,h,tone=W,tilt=0,flip=1,soff=0):
    o,a,b,d=survey(f)
    u=a*cos(tilt)+b*sin(tilt)
    v=(-a*sin(tilt)+b*cos(tilt))*flip
    p=o+x*a+y*b
    tip=p+h*v-.08*h*u
    l,r=p-.5*w*u,p+.5*w*u
    near=p-d*w*.32
    back=p+d*w*.32
    for j,(start,end) in enumerate(((l,near),(near,r),(r,back),(back,l))):
        s.geo([[tip,tip+.002*u],[start,end]],'tile',[tone,N,I,B][j],t0=.07,t1=.79)
        s.rod(start,tip,.12,[C,I,M,C][j],d)
    for t in (.19,.27,.31):
        s.rod(l*(1.-t)+tip*t,near*(1.-t)+tip*t,.35 if t!=.19 else 1.,R if t==.19 else C,d)

def bow(s,f,x,y,r,a,b,w,tone,tip=0.,bank=0.,tex='flat',flags=0,n=68,event=0.):
    p,u,v,d=survey(f)
    pos=p+u*x+v*y
    h=np.linspace(a*D,b*D,n)
    z=np.linspace(0.,1.,n)
    base=np.outer(np.cos(h),u)+np.outer(np.sin(h),v)
    pts=pos+base*r+np.outer(z*tip+np.sin(z*pi)*bank,d)
    s.geo(np.stack([pts-w*.5*base,pts+w*.5*base],axis=1),tex,tone,flags,t1=2.,event=event)
def girder(s,a,b,x,y,w,ang,hue=M):
    s.band(a,b,x,y,w,'tile',B,ang,times=5.)
    def side(dx):return lambda t:(x(t) if callable(x) else x)+dx*np.cos((ang(t) if callable(ang) else ang)*D)
    def vert(dx):return lambda t:(y(t) if callable(y) else y)+dx*np.sin((ang(t) if callable(ang) else ang)*D)+.096
    for d,r,c in [(-.52,.047,W),(.54,.054,C),(-.34,.08,hue),(.35,.046,N)]:
        s.band(a,b,side(w*d),vert(w*d),w*r,'flat',c,ang)
def cloud(s,f,x,y,w,tone=W,angle=0):
    s.card(f,x,y,w,w*.56,'crest',tone,angle,ry=9)
def coast(s,l,h,side=-1,color=W):
    for j,f in enumerate(range(l,h,37)):
        s.card(f,side*(39+7*sin(j*4.)),-15-5*cos(j*2.8),80,43,'citadel',color,angle=-10*side,ry=51*side)
def well(s):
    # Crossing the back of the aperture: the lake still exists far below the first ledge.
    o,a,b,d=survey(8334)
    s.page(o-b*29-d*7,a*95,d*95,'lake',0)
    s.page(o+b*56+d*9,a*114,-d*110,'citadel',B)
    for i in [-1,1]:
        coast(s,8311+4*i,8419,i,N if i>0 else W)
        s.band(8290,8382,lambda t:i*(13.+2.*np.sin(t*.08)),-9.,9.,'district',P,slant=i*13,times=1.6)
        girder(s,8281,8375,i*8.,-8.4,1.6,15*i,M if i<0 else R)
        for j,t in enumerate([8298,8311,8329,8336,8354,8365,8389]):
            size=2.52+2.55*(.5+.5*sin(t*.85*i))
            reed(s,t+(0 if i<0 else 6),i*(size+3.+4.*sin(j*1.7)**2),-10.8,size*1.4,10+18*sin(i*.75+j*2.57)**2,W,-i*(.21+.14*sin(j)))
        for j,t in enumerate([8318,8350,8376,8413]):
            cloud(s,t+4*i,i*(30.-2.*(j%2)),(-1)**j*14.,34+6*j,L,0 if i<0 else 170)
    # A laminated silver rail rises continuously through the nearest crown.
    def gate(t,a,tilt,turn):
        x,y=a
        for rr,w,tone,tx in [(1.,2.75,B,'district'),(.89,.14,C,'flat'),(1.13,.38,I,'flat'),(1.17,.25,turn,'flat')]:
            bow(s,t,x,y,10*rr,tilt,tilt+204,w,tone,11,3.6,tx)
    gate(8310,(2,1),-30,M)
    gate(8343,(-2,-.5),120,R)
    gate(8380,(-3,2),-71,M)
    s.band(8294,8358,0,-8.,15.9,'glass',0,times=1.25)
    for j in [-1,1]:s.band(8293,8354,j*.24,-7.9,.112,'flat',C)
    # A large bent sheet forms a horizon ahead; its banking and the camera have different axes.
    bend=lambda t:(t-8368)*1.68
    offset=lambda t:-8.7*np.sin(bend(t)*D)
    altitude=lambda t:-8.7*np.cos(bend(t)*D)
    s.band(8353,8449,offset,altitude,41.,'morning',P,lambda t:-bend(t),times=1.27)
    for i in (-1,1):
        s.band(8354,8449,lambda t:offset(t)+i*np.cos(bend(t)*D)*18,
                 lambda t:altitude(t)-i*np.sin(bend(t)*D)*18,4.,'chart',B,lambda t:-bend(t),times=4)
        girder(s,8354,8449,lambda t:offset(t)+i*np.cos(bend(t)*D)*11,
               lambda t:altitude(t)+1.-i*np.sin(bend(t)*D)*11,1.36,lambda t:-bend(t),R if i==1 else M)
    # Folded photographic prints seen edge-on first, then read through the inside of the rail.
    for j,t in enumerate([8367,8382,8390,8402,8418]):
        side=1 if j%2==0 else -1
        s.card(t,10*side,5+side,13,31,'citadel',P if j==2 else B,side*6,rx=-40,ry=side*18)
    cloud(s,8392,-19,13,36,P,-57)
    cloud(s,8402,21,8,42,R,144)
    cloud(s,8409,3,-17,38,L,17)
    # Diagonal curved shell jaw and the long brass eye of the loom.
    for off,c in [(0,B),(.19,C),(.52,R)]:
        bow(s,8409,1,12,16+off,118,326,.4,c,13,-5)
    for j,t in enumerate([8406,8415,8424,8433,8442]):
        s.card(t,(-1)**j*10,6,14,23,'Spine',L,11*(-1)**j,ry=49)
def shuttle(s):
    # Two prismatic arms converge, the central eye emits the painted cloth.
    o,u,v,d=survey(8457)
    for j,sign in enumerate([-1,1]):
        h=np.linspace(-.08,1.05,136)
        B0=np.outer(h*83-52,d)+o
        arm=B0+np.outer((6.+12.*np.square(np.sin(h*3.36)))*sign,u)+np.outer(2.5-15*(h-.37),v)
        span=np.outer(5.+15.*np.sin(pi*h)**2,u*sign+.34*v)
        for k,l,mat,tone in [(0,1,'district',B),(-.03,0,'flat',I),(.02,.073,'flat',C),(.82,.96,'flat',M if j else R),(.11,.57,'vapor',N),(.68,.74,'flat',W)]:
            s.geo(np.stack([arm+k*span,arm+l*span],1),mat,tone,t1=3)
    for k,t in enumerate((8419,8441,8467,8488,8506,8526,8555)):
        if k<3:
            s.card(t,(k-1)*5,-10,46,25,'pipes' if 'pipes' in MATERIAL else 'citadel',P,12,rx=37)
        cloud(s,t,-17 if k%2 else 18,(-1)**k*7,25,N if k==1 else L,k*52.)
    for i in (-1,1):
        girder(s,8414,8578,lambda t:i*(7+5.2*np.sin(.045*(t-8424))**2),lambda t:-4.-sin(i)*3.*np.sin(t*.04),2.42,lambda t:i*(t-8410)*.36, R if i>0 else M)
        for j,t in enumerate([8424,8449,8460,8487]):
            reed(s,t+(2 if i>0 else -2),i*(7+j*1.62),-11.,4.6,23+j*2,N,-i*.19)
        # Bowed loom strings cross the camera path tangentially, never a repeating tunnel.
        for j in range(13):
            t=8446+j*2.8
            a=axispoint(t,i*(12.-j*.37),-5.)
            b=axispoint(t+7.,i*(4.+j*1.2),12.4)
            s.rod(a,b,.075+.018*(j%4),[M,N,C,R][j%4])
    for r,w,tone,tx in [(15.9,5.,B,'district'),(13.44,.26,C,'flat'),(13.15,.33,M,'flat'),(18.5,.39,W,'flat')]:
        bow(s,8447,4.,6,r,45,308,w,tone,22,-12,tx)
    for r,w,tone,tx in [(12.,3.,P,'citadel'),(10.4,.26,I,'flat'),(10.,.29,R,'flat'),(13.5,.35,C,'flat')]:
        bow(s,8467,-1.,-5,r,-25,151,w,tone,20,11,tx)
    for f in [8474,8494,8513]:
        s.card(f,15 if f!=8494 else -14,7,18,40,'brine',M if f==8494 else L,23,ry=60)
    # Rollers are cylindrical meshes in the same depth test as the cloth.
    for i,f in enumerate([8529,8565,8600]):
        o,a,b,d=survey(f)
        th=(-7+5*i)*D;u=cos(th)*a+sin(th)*b;v=cos(th)*b-sin(th)*a
        cen=o+v*(13.-i*.7)
        alpha=np.linspace(0,tau,100)
        rad=10.2-.41*i
        pts=cen+rad*(np.outer(np.sin(alpha),d)+np.outer(np.cos(alpha),v))
        s.geo(np.stack([pts-22*u,pts+22*u],axis=1),['morning','district','glass'][i],[N,P,R][i],11,event=f)
        if i==2:
            pts2=cen+(pts-cen)*1.009
            s.geo(np.stack([pts2-21*u,pts2+21*u],axis=1),'bloom',L,11,event=f)
        for x in [-22,-20,-18,0,18,20,22]:
            c=pts+(pts-cen)*.013+x*u
            s.geo(np.stack([c-.26*u,c+.26*u],1),'flat',I if x==0 else W)
        for j in (-1,1):
            s.page(cen+22.2*u*j,d*rad,v*rad,'district',B,flags=17)
            s.page(cen+22.45*u*j,d*(rad*.68),v*(rad*.68),'tile',N,flags=17)
            s.rod(cen+21.8*u*j,cen+25*u*j-v*26,4.,W)
    height=lambda t:-4.6-.76*np.sin(.174*(t-8529))
    for j,(l,h,tx,hue) in enumerate([(8468,8529,'sky',0),(8529,8565,'glass',0),(8565,8600,'lake',0),(8600,8635,'district',P)]):
        s.band(l,h,0,height,29,tx,hue,flags=4)
        for i in [-1,1]:
            girder(s,l,h,14.4*i,height,1.22,0,R if i==1 else M)
    for i in range(13):
        f=8597+i*3
        s.card(f,7.7*sin(i*1.45),-3.3,9.+i*.2,10.,'bloom',M if i%3 else R,angle=15*sin(i),rx=77)
    for i,f in enumerate([8496,8521,8546,8571,8581,8611,8623]):
        for sg in [-1,1]:
            s.card(f,sg*21,-3,36,13,'citadel',N if i%2 else B,rx=12,ry=59*sg)
            if (i+sg)%2:cloud(s,f-7,sg*28,9,38,L,144 if sg==1 else -60)
def summit(s):
    # The sheets cleave at their centre stitch. The teeth clear by unequal distances.
    for side in [-1,1]:
        for j in range(14):
            f=8623+j*3.86+1.33*side
            o,a,b,d=survey(f)
            phi=(.07+j*.075)*side
            point=o+side*a*(1.5+.3*j)-b*(3.+.4*j)
            upper=point+(a*cos(phi)+b*sin(phi))*side*(18.+j*.49)
            s.geo([[upper-d*1.89,upper+d*1.89],[point-d*1.77,point+d*1.77]],'district' if j%3 else 'vapor',P if j<6 else N,2,event=f)
            s.rod(upper+d*1.87,point+d*1.87,.18,C if j%5 else R)
        coast(s,8639,8753,side,P)
        girder(s,8623,8778,lambda t:side*(2.7+.00088*(t-8681)**2),
               lambda t:-4.+(t-8647)*.035-5.*np.sin((t-8647)*.028)**2,1.6,side*13,M if side<0 else R)
        for i,t in enumerate([8650,8669,8680,8690,8705,8716,8728,8740]):
            h=23+9*sin(t*.53)
            reed(s,t+1.4*side,side*(12+4*cos(t*.29)),-13,3.3+1.4*sin(t),h,N,-side*.15)
            if i%2==1:cloud(s,t,side*26.,6*side,33,W if i<7 else B,45*side)
    for k in range(3):
        s.band(8665,8763,lambda t:(12.+k*1.8)*np.sin(.043*(t-8665)+k*2),lambda t:(12.+k*1.8)*np.cos(.043*(t-8665)+k*2),
               4.+2*k,'citadel',L if k==1 else B,lambda t:-(.043*(t-8665)+k*2)/D+90,times=3)
    for j in range(14):
        f=8731+j*4.6
        a=j*1.53
        cloud(s,f,cos(a)*(22.+j*.74),sin(a)*(19.+j*.61),26.+(j%4)*8,N if j in (4,6,10,11) else B if j>6 else L,a/D+122.)
    # A tilted bight of the sky shell: the dark, embossed city is over our heads.
    for i in (-1,1):
        for j in range(7):
            w=5.+i*.25+j*1.65
            f=8760+j*10.8+i*3.7
            p,u,v,d=survey(f)
            arm=u*(i*w)+v*(7.+j*1.2)
            s.page(p+arm,arm*.61,v*8+d*8,'citadel',B if j<3 else N,flags=3,event=j)
        girder(s,8768,8842,lambda t:i*(1.67+.0014*(t-8840)**2),lambda t:-3.28-.0014*(t-8812.)**2,
              1.02,lambda t:19.*i+.29*(t-8784.),R if i>0 else M)
    for k,f in enumerate([8775,8788,8801,8811,8828,8834,8839,8842]):
        side=(-1)**k
        theta=-52.+k*36
        for r,w,tone,tex in [(10,.83,B,'district'),(9.55,.12,C,'flat'),(9.3,.13,R if side>0 else M,'flat')]:
            bow(s,f,side*3,-2.,r*(.56 if k>4 else 1.),theta,theta+166,w,tone,6,4,tex)
    # The star cleaves a single wall. Each plate escapes radially before the camera reaches it.
    for i in range(17):
        a=2*pi*i/17
        b=a+2*pi/17+.001
        v=np.linspace(a,b,5)
        outer=np.stack([np.cos(v),np.sin(v),v*0],axis=1)
        o=np.array([18.,212.,49.8])
        pts=np.stack([o+outer*127.-[0,0,21],o+outer*1.25,o+outer*.03])
        s.geo(pts,'district',B,6,event=8866.+2.*sin(i))
    for t in (8781,8810,8829):
        cloud(s,t,26,-7,39,N,15)
        cloud(s,t+5,-23,-4,34,B,172)
def build(s,first,last):
    if first<8512:well(s)
    if first<8710 and last>8210:shuttle(s)
    if first<8920 and last>8390:summit(s)
