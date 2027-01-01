"""Horizon relief, prismatic corolla, herbarium, folded sky, two printed shores."""
from graver import *

def relief():
    def shelf(r=1700,x=-2.57,y=-1.53):
        return arc(1679,1932,r,r,x,y)
    p=Block(6356)
    p.ribbon(shelf(1693),21,paper)
    p.ribbon(shelf(1720),9,blue)
    p.wash(shelf(1687,-2.52,-1.69),3,18,mint)
    town(p,shelf(1712,-2.45,-2.02),39,168,(blue,paper,ice,black),-1)
    p.save()
    p=Block(6365)
    p.ribbon(shelf(1620,-2.61,-1.92),58,blue)
    town(p,shelf(1683,-2.41,-1.9),37,275,(paper,blue,black,paper),1,.093)
    for i in range(12):
        p.line(shelf(1683-5*i,-2.43+.008*i,-1.88-.009*i),paper if i%4 else mint,1.78)
    p.save()
    p=Block(6369)
    town(p,shelf(1722,-1.959,-1.58),25,231,(paper,dots,blue,blue),-1,-.17)
    p.wash(shelf(1716,-2.33,-1.58),1,13,rose)
    lip=curve((815,430),(981,227),(1215,129),(1660,154))
    p.wash(lip,1,19,blue)
    for i in range(4):
        p.line(lip+[8*i,-8*i],blue,.9)
    p.save()
    p=Block(6376)
    for i in range(16):
        t=i/16
        a=-2.01+t*.39
        o=v((1679,1932))+1690*v((cos(a),sin(a)))
        pt=o+np.array((242*t-55,238+270*(.5+.5*sin(i*3.2))))
        facet(p,o,pt,18+32*sin(i*2.13)**2,(paper,blue,pale,mint,black),1,.52)
    town(p,shelf(1695,-1.965,-1.7),24,132,(blue,black,paper,pale),1)
    p.save()
    p=Block(6383)
    # A cut through the paper contains bright facets from the next vista.
    hinge=(1011,364)
    for i,(pt,w) in enumerate([((1552,79),73),((1266,-108),67),((856,-105),79),((695,665),39),((1090,-61),43)]):
        facet(p,hinge,pt,w,(paper,blue,ice,pale,black) if i!=1 else (dots,rose,blue,paper,paper))
    star(p,hinge,(139,121),black,-.28)
    star(p,hinge,(106,88),paper,-.28)
    p.save()

def crown():
    hub=v((915.,532.))
    def cone(p,members,table):
        for j,(x,y,r) in enumerate(members):
            facet(p,hub+(0,1.73*(j-1)),(x,y),r,table[j%len(table)],1,p.rng.uniform(.14,.77))
        p.save()
    a=(dots,black,paper,blue,paper)
    b=(blue,paper,mint,black,ice)
    c=(paper,dots,ink,pale,blue)
    d=(blue,rose,petal,blue,paper)
    cone(Block(6427),[(427,57,114),(64,351,86),(395,239,53),(776,51,79),(598,281,68)],[a,b,c])
    cone(Block(6431),[(514,801,136),(51,931,67),(192,587,73),(574,652,81)],[c,b,c,a])
    p=Block(6435)
    cone(p,[(1553,823,91),(1512,514,86),(1061,949,143),(1318,943,53),(939,764,56)],[c,a,b,d])
    p=Block(6440)
    # The geode cleaves open along the space between its two halves.
    blade=curve((1405,-70),(956,253),(792,703),(346,994))
    p.ribbon(blade,41,paper)
    p.ribbon(blade,25,blue)
    p.line(blade,ice,7)
    for i in range(8):p.line(blade+v((42+4*i,5)),black if i%3 else rose,1.)
    p.save()
    p=Block(6446)
    for i in range(47):
        k=i/46.
        a=.82+4.21*k
        h=np.array((cos(a),sin(a)))
        L=102+123*abs(sin(a*2.16))+37*p.rng.random()
        p.nick(hub+h*72,hub+h*L,mint if i%5==0 else blue,9.7 if i%3 else 4)
    p.dot(hub,121,103,-42,paper)
    p.dot(hub,103,74,-42,dots)
    p.save()
    p=Block(6448)
    town(p,arc(919,530,94,64,-3.2,-.41,-.65),25,85,(blue,black,paper,ink),1)
    p.wash(curve((901,549),(1226,253),(1205,101),(1426,-83)),10,1,rose)
    star(p,(1150,341),(119,182),paper,-.55)
    p.save()
    p=Block(6451)
    for path,w in [(curve((878,575),(900,420),(976,170),(878,-71)),95),
                   (curve((879,573),(687,577),(494,480),(351,471)),62)]:
        pinna(p,path,w,paper,black,rail=blue,secondary=True)
    star(p,hub,(213,131),black,-.71)
    star(p,hub,(123,87),paper,-.71)
    p.save()

def herb():
    stalk=curve((714,967),(738,571),(915,678),(813,161))
    left=curve((757,722),(671,624),(458,554),(385,313))
    right=curve((790,633),(845,428),(1115,595),(1210,181))
    p=Block(6499)
    p.wash(stalk,21,1,paper)
    p.wash(stalk+(-4,0),8,1,rose)
    p.wash(left,13,1,rose)
    p.wash(left+(7,-7),8,0,paper)
    for i in range(13):
        a=i/13.
        p.nick(stalk[15*i//2],(700+126*a,822-411*a),paper,2.45)
    p.save()
    p=Block(6503)
    pinna(p,curve((606,597),(352,571),(192,463),(-69,502)),106,paper,blue,rail=mint,secondary=True)
    pinna(p,curve((551,539),(433,318),(437,191),(311,46)),78,ice,black,rail=paper,secondary=True)
    p.save()
    p=Block(6506)
    p.wash(right,17,2,paper)
    p.wash(right,6,1,rose)
    for i in range(18):
        t=.18+i*.038
        a=right[int(149*t)]
        x,y=a
        side=(-1.)**i
        L=66+99*sin(i*.45)**2
        tail=curve(a,(x+.03*L,y-L*.45*side),(x+.36*L*side,y-.85*L*side),(x+L*side,y-.79*L*side))
        p.wash(tail,5,1,paper)
        p.dot(tail[-1],7,16,48,rose if i in (3,4,17) else paper)
    p.save()
    p=Block(6510)
    # A branch crosses the circumference; its engraving changes polarity over the page.
    pinna(p,curve((1025,445),(1230,264),(1523,418),(1654,217)),136,blue,paper,rail=mint,density=30,secondary=True)
    pinna(p,curve((1086,400),(1234,306),(1326,37),(1468,-99)),87,paper,blue,rail=dots,secondary=True)
    p.save()
    p=Block(6514)
    for i in range(39):
        a=i/39*3.73-3.37
        R=p.rng.uniform(68,162)
        o=stalk[-1]+(2,18)
        d=v([cos(a),sin(a)])
        path=curve(o,o+d*27,o+d*R+normal(d)*33,o+d*R)
        p.wash(path,2.1,.84,paper)
        p.dot(path[-1],3+3*i%4,11+i%5,a*180/pi-87,paper if i%6 else mint)
    for i,pt in enumerate([(652,143),(790,15),(1021,70),(989,303),(700,395)]):
        o=stalk[-1]+(4,33)
        d=unit(v(pt)-o)
        pinna(p,curve(o,o+57*d,o+123*d+normal(d)*38,pt),34+14*(i%2),paper,blue,rail=pale,density=13)
    p.save()
    p=Block(6517)
    pinna(p,curve((742,766),(525,612),(317,702),(222,840)),139,dots,blue,rail=paper,secondary=True)
    pinna(p,curve((745,727),(886,679),(1143,626),(1397,863)),92,blue,paper,rail=ice,secondary=True)
    p.save()
    p=Block(6523)
    pinna(p,curve((715,951),(681,522),(763,440),(651,222)),75,paper,blue,rail=paper,density=31)
    pinna(p,curve((756,825),(887,637),(1067,660),(1294,468)),72,mint,black,rail=paper,secondary=True)
    p.wash(stalk,11,1,rose)
    star(p,(819,186),(79,96),paper,.17)
    p.save()
    p=Block(6525)
    path=curve((731,952),(665,625),(987,569),(805,-72))
    p.ribbon(path,26,paper)
    p.ribbon(path,16,rose)
    p.ribbon(path,11,blue)
    for i in range(5):p.line(path+(31+6*i,4),paper if i%2 else blue,2.2)
    p.save()

def plume():
    o=np.array((843.,964.))
    quill=curve(o,(892,338),(1324,294),(1633,-73))
    p=Block(6637)
    pinna(p,quill,214,blue,paper,rail=dots,density=41,secondary=True)
    p.wash(quill,18,.6,mint)
    p.save()
    p=Block(6642)
    pinna(p,curve((854,883),(856,593),(573,144),(906,-90)),148,paper,blue,rail=ice,density=29,secondary=True)
    p.save()
    p=Block(6646)
    for i in range(22):
        x=i/22
        path=curve(o,(569-121*x,602),(318+289*x,620-318*x),(-50+615*x,730-848*x))
        p.wash(path,12,.6,paper if i%3==0 else mint if i%5==0 else blue)
        p.dot(path[-1],38*x+15,7+x*4,29*x,blue if i%6 else rose)
    p.save()
    p=Block(6650)
    pinna(p,curve((867,824),(1131,446),(1346,763),(1711,383)),108,pale,blue,rail=paper,density=27,secondary=True)
    path=curve((815,938),(520,556),(518,327),(196,-40))
    pinna(p,path,90,blue,paper,rail=rose,density=28)
    p.save()
    p=Block(6656)
    for i in range(31):
        a=i/31.
        path=curve(o,(1075,743),(1436,804),(1741,1050-518*a))
        p.wash(path,3.6 if i%4==0 else 1.2,.74,mint if i%6==0 else blue)
    p.wash(quill,23,3,paper)
    p.wash(quill,11,1,rose)
    town(p,quill[32:116],37,101,(paper,blue,mint,black),-1)
    p.save()
    p=Block(6662)
    under=curve((-74,628),(531,958),(1115,433),(1590,-30))
    p.wash(under,133,1,paper)
    p.wash(under,61,1,dots)
    p.wash(under,16,.8,blue)
    for i in range(9):p.line(under+(0,65+9*i),blue if i>0 else rose,1.15)
    p.save()

def shores():
    up=curve((-45,45),(492,456),(1087,822),(1377,-95))
    low=curve((155,955),(632,134),(1060,52),(1671,515))
    p=Block(6707)
    p.ribbon(up,29,paper)
    p.ribbon(up,14,blue)
    town(p,up[6:71],37,151,(paper,ink,blue,mint),1,-.11)
    p.save()
    p=Block(6716)
    town(p,low[89:149],29,117,(paper,dots,blue,mint),-1,.4)
    p.wash(low,24,3,paper)
    p.wash(low,12,1,mint)
    p.save()
    p=Block(6719)
    path=curve((1722,135),(1240,101),(1123,430),(899,348))
    for i in range(14):
        p.wash(path+[.1*i,i*8],6 if i%4 else 10,.8,paper if i%4 else rose)
    p.save()
    p=Block(6721)
    ridge=curve((-73,812),(558,956),(841,208),(1711,186))
    p.wash(ridge,142,1,paper)
    p.wash(ridge,88,.1,dots)
    p.wash(ridge,24,1,blue)
    town(p,ridge[18:72],41,242,(black,paper,mint,ink),-1,-.11)
    p.save()
    p=Block(6726)
    for i in range(18):
        v0=low[81]
        d=i/18.
        q=curve(v0,(1176,225),(1482,472),(1740,892-472*d*d))
        p.wash(q,3.6,2.1,rose if i%5==0 else blue)
    pinna(p,curve((937,293),(1078,107),(1616,353),(1723,249)),77,paper,blue,rail=ice,secondary=True)
    p.save()
    p=Block(6729)
    p.ribbon(low[58:127],33,paper)
    p.ribbon(low[58:127],17,blue)
    town(p,low[63:113],38,186,(dots,paper,blue,ink),1,.09)
    p.save()
    p=Block(6732)
    for r,clr in [(91,paper),(52,blue),(17,ice),(9,black)]:
        p.wash(curve((1817,323),(1087,249),(701,274),(-55,984)),r,3,clr)
    p.save()
if __name__=='__main__':
    for draw in (relief,crown,herb,plume,shores):
        draw()
        print(draw.__name__,flush=True)
