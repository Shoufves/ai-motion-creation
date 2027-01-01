"""The seed chamber, moon-tide and ice drop. Copper proofs in score order."""
from graver import *

def pollen(p,origin,axes,values,base,sweep,major,minor,stem):
    for i,angle in enumerate(values):
        d=np.array([cos(angle),sin(angle)])
        h=normal(d)
        r=base+p.rng.uniform(.07,1.)*sweep
        a=origin+d*axes
        tip=origin+d*r
        path=curve(a,a+.22*(tip-a)+23*h,tip-.17*(tip-a)+12*h,tip)
        p.wash(path,p.rng.uniform(1.,4.),.68,stem)
        w=p.rng.uniform(3.,10.)
        theta=angle*180/pi+p.rng.uniform(-21.,7.)
        p.dot(tip,w*2.5,w,theta,major if i%4 else minor)
        p.dot(tip,w*.91,w*.24,theta,paper if major!=paper else blue)
def berry():
    o=v((595,475))
    p=Block(5794)
    under=curve((335,500),(432,720),(708,755),(857,438))
    p.ribbon(under,37,blue)
    p.ribbon(under,27,dots)
    p.wash(under,8,1,rose)
    pollen(p,o,186,np.linspace(.58,2.78,39),221,51,paper,mint,paper)
    for i in range(19):
        angle=3.34+i*.142
        point=v((610,341))+108*v((cos(angle),sin(angle)))
        p.dot(point,24.,7.,angle*180/pi,blue if i%3 else mint)
    p.save()
    p=Block(5799)
    pinna(p,curve((343,550),(145,603),(127,847),(-47,803)),65,blue,paper,rail=mint,secondary=True)
    p.wash(curve((628,133),(487,233),(374,301),(344,504)),5,3,blue)
    p.save()
    p=Block(5803)
    pollen(p,o,257,np.linspace(.2,1.61,49),368,107,blue,rose,blue)
    p.wash(arc(595,475,321,321,.31,1.36),8,2,mint)
    p.save()
    p=Block(5807)
    # Cross-section of ovules, leaving the white seed slit free.
    for i in range(9):
        u=.22+i*.305
        tip=o+232*v((cos(u),sin(u)))
        pt=tip-89*v((cos(u+.32),sin(u+.32)))
        if pt[1]<486:continue
        angle=u*180/pi-13.
        p.dot(pt,57,24,angle,paper)
        p.dot(pt,47,19,angle,dots)
        p.dot(pt,36,13,angle,black)
        p.dot(pt,21,6,angle,rose if i in (2,5,6) else mint)
    p.save()
    p=Block(5810)
    # A median nerve grows inside the original, right-facing wing.
    path=curve((846,393),(1115,161),(1307,170),(1536,203))
    for k in range(6):
        p.wash(path+(-13*k,-8*k),10-k,1.6,blue if k%2 else paper)
    for k in range(35):
        a=path[11+3*k]
        rel=np.sin((k+3)*pi/38)
        h=rel*131
        p.line(curve(a,a+(52,5),a+(146,h*.68),a+(164,h)),paper,2.16)
    p.wash(path,12,1,mint)
    p.save()
    p=Block(5814)
    for i in range(18):
        ph=i*pi/9
        pt=(610+135*cos(ph),339+124*sin(ph))
        p.dot(pt,15.,5.,ph*180/pi,ice if i%6 else rose)
    pollen(p,v((599,457)),277,np.linspace(3.48,4.62,24),310,146,blue,mint,black)
    p.save()
    p=Block(5821)
    q=curve((843,472),(1159,227),(1278,587),(1660,397))
    pinna(p,q,54,paper,blue,rail=mint,flute=.87,secondary=True)
    star(p,(592,386),(152,85),paper,-.18)
    star(p,(592,386),(63,34),ice,-.18)
    p.save()

def moon():
    o=v((615.,251.))
    # A negative horizon follows the rising edge of the preceding printed sea.
    ridge=curve((-61,359),(391,362),(747,451),(1199,1030))
    p=Block(5865)
    p.wash(ridge,11,1,paper)
    town(p,ridge[0:58],33,197,(paper,blue,black,pale),1,-.2)
    p.save()
    p=Block(5869)
    cap=arc(615,251,309,310,-1.49,2.38)
    seam=curve((387,469),(623,362),(601,162),(640,-61))
    p.poly(np.vstack((cap,seam)),blue)
    p.wash(seam,18,2,rose)
    for i in range(18):
        p.wash(arc(615,251,303-11*i,306-11*i,-1.33+.028*i,.58+i*.072),1,2,paper)
    p.save()
    p=Block(5873)
    hinge=curve((286,315),(491,272),(741,383),(896,167))
    p.ribbon(hinge,11,paper)
    town(p,hinge[17:116],33,116,(black,pale,blue,mint),-1,.24)
    p.wash(hinge,7,1,rose)
    p.save()
    p=Block(5882)
    port=curve((764,502),(951,412),(1142,253),(1690,122))
    p.wash(port,82,2,paper)
    p.wash(port,54,1,dots)
    p.wash(port,22,1,blue)
    for i in range(17):p.wash(port+(18*i,11*i),2,.69,blue if i%7 else mint)
    p.save()
    p=Block(5884)
    for i in range(21):
        t=(.018+.031*i)
        x=734+809*t
        y=496-421*t
        v0=(x,y)
        tip=(x+131*t,y+119+93*sin(11.*t)**2)
        facet(p,v0,tip,23*t+13,(paper,dots,black,rose,blue) if i%6==0 else (blue,paper,pale,mint,black))
    p.save()
    p=Block(5886)
    town(p,curve((955,395),(1106,341),(1311,241),(1717,128)),41,165,(blue,paper,black,blue),-1,.17)
    p.line(curve((815,541),(964,650),(1283,214),(1720,162)),rose,6)
    p.save()
    p=Block(5889)
    for i in range(7):
        o0=o+(141,7)
        th=-.63+.191*i
        tip=o0+v([cos(th),sin(th)])*(131+79*(i%3))
        facet(p,o0,tip,25,(paper,blue,pale,ice,paper))
    star(p,o+(141,7),(103,147),paper,.2)
    p.save()
    p=Block(5892)
    for tip,x,y,r in [((525,689),587,534,26),((1363,549),1215,308,59),((580,738),721,446,35)]:
        facet(p,(x,y),tip,r,(dots,blue,ice,paper,black))
    # The pointed end of the next moving crystal sits on this last printed roof.
    tip=v((1214,174))
    p.poly([(576,946),(831,487),tip,(923,701),(799,970)],paper)
    p.poly([(561,946),(831,487),tip,(824,538),(702,949)],blue)
    p.poly([(950,948),(928,674),tip,(1009,771)],dots)
    p.wash(curve((536,933),(741,611),(961,414),tip),19,.9,rose)
    for k in range(12):
        p.wash(curve((668+17*k,945),(823+15*k,633),(941+12*k,447),tip),3.7,.38,paper if k%4 else black)
    p.save()

def icehouse():
    tip=v((884.,842.))
    apex=v((646.,85.))
    p=Block(5932)
    p.poly([(646,85),(1085,565),(884,842)],dots)
    p.line([apex,tip],blue,3)
    for i in range(5):
        p.wash(curve(tip,(763-117*i,479),(662,240+i*32),apex),4,1,paper)
    p.save()
    p=Block(5937)
    trace=curve((548,647),(516,353),(859,713),(1097,456))
    p.wash(trace,32,8,blue)
    p.wash(trace,13,3,mint)
    town(p,trace[23:116],21,146,(paper,blue,blue,pale),-1)
    p.save()
    p=Block(5941)
    # Against the white real horizon, a darker, upside-down one.
    for i in range(16):
        trace=curve((452,553+i*2),(712,589+i*11),(1200,471+i*8),(1672,313+9*i))
        p.line(trace,blue if i%7 else rose,2.1 if i else 13)
    town(p,trace[71:],35,174,(dots,blue,paper,blue),1,-.17)
    p.save()
    p=Block(5944)
    for i in range(40):
        a=i/39
        b=(178-220*a,229+644*a)
        path=curve(tip,(807,590+173*a),(61+a*303,648),b)
        p.wash(path,2.73,1.13,mint if i%5==0 else paper if i%4==0 else blue)
        p.dot(b,9,4,-37,blue)
    p.save()
    p=Block(5952)
    for i in range(10):
        angle=.41+i*.214
        end=(765+221*cos(angle),414+344*sin(angle))
        facet(p,apex,end,21+9*sin(i*3.6),(paper,blue,ice,pale,black) if i%3 else (ink,black,paper,rose,paper))
    star(p,(722,342),(58,139),paper,-.33)
    p.save()
    p=Block(5961)
    path=curve((1363,-69),(1130,297),(1304,512),(813,955))
    p.ribbon(path,74,paper)
    p.wash(path,54,3,dots)
    p.wash(path,29,2,blue)
    for i in range(13):
        p.wash(path+(17*i,0),5,1.3,rose if i==3 else blue)
    p.save()
    p=Block(5963)
    for i in range(6):
        path=curve((499+67*i,-62),(287+99*i,131),(1351-127*i,652),(695+64*i,1001))
        p.wash(path,39-3*i,3,blue if i%2 else paper)
        p.line(path+(19,5),mint if i%3 else rose,4)
    p.save()
if __name__=='__main__':
    for draw in (berry,moon,icehouse):
        draw()
        print(draw.__name__,flush=True)
