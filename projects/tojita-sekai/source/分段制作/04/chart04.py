"""04, section four: the wake as a die cutting a chart."""
from press import *
from silvers import sight,rush

# Breakwater island groups. The flight runs down -x. There is open water along z=0.
REEF=((-148,29,15.,-12),(-98,59,26.,17),(-69,44,29.,61),(-54,60,12.,14),
      (-33,63,17.,-13),(6,57,10.,31),(37,98,31.,18),(58,79,12.,3),(85,65,13.,44),
      (-36,-41,12.,43),(-118,-38,11.,22),(-163,-57,21.,-13),(-207,63,34.,31),
      (-234,-35,13.,56),(-293,57,29.,-28),(-362,-69,24.,13),(-343,49,17.,-22))
def domain(s,f,cam,focus,lens,angle,offset,keel,br,phase=0,size=1.,haze=68,clouds=True):
    s.start('dafffe')
    optic=sight(cam,focus,lens,angle)
    u=dict(aim=(*offset,0.,0.),optic=optic,place=(*cam,0.),phase=phase,
           action=(haze,br,keel,0.),land=(0.,0.,0.,0.),beat=(0.,0.,0.,0.),slab=0)
    tex=dict(bay='BayRaw',foil='@Foil',city='Chasm',litho='Azure',art='crest')
    s.custom('scape',uniforms=u,**tex)
    s.sheet(True)
    for side in (-1,1):
        u['land']=(side,.0,.0,.0)
        u['slab']=1
        s.custom('scape',410,96,u,**tex)
        u['slab']=2
        s.custom('scape',240,16,u,strips=True,**tex)
        u['slab']=5
        s.custom('scape',6,312,u,strips=True,**tex)
    u['slab']=6
    u['beat']=(21.+24*sin(f*.18),-4.+3.*sin(f*.35),size,.0)
    s.custom('scape',128,68,u,**tex)
    for i,(x,z,r,theta) in enumerate(REEF):
        if abs(x-cam[0])>haze*2.91:continue
        n=123
        u['slab']=3
        u['beat']=(x,z,theta,0.)
        u['land']=(float(z>0)*2.-1.,r,n,i*23.71)
        s.custom('scape',4,2*n*9,u,strips=(9,),**tex)
    if clouds:
        u['slab']=4
        for i,(x,y,z,r) in enumerate([(-196,28,75,65),(-107,12,69,39),(-34,25,91,65),(68,17,107,46),(-291,17,96,60)]):
            u['beat']=(x+.046*(f-5193),y,z,.0)
            u['land']=(1.,r,r*.534,i)
            s.custom('scape',1,1,u,**tex)
    s.sheet()

def atlas(s,f):
    t=cut(f,5193,5259)
    a=out(f,5192.81,5198,3)
    b=out(f,5201.5,5205,2)
    c=out(f,5210.3,5215,3)
    d=out(f,5218.87,5223,2.3)
    e=out(f,5225.,5229,3)
    g=out(f,5228.11,5232,3)
    h=out(f,5234.23,5239,3)
    j=out(f,5241.,5245,2)
    m=out(f,5245.28,5249,3)
    p=out(f,5251.58,5255,3)
    q=out(f,5254.4,5259,2)
    k=30.-1.91*(f-5193)-7.*c-3.*d-6.*m
    if f<5225:
        distance=3.+6.9*a-4.3*b+16.*c+24.*d
        loc=(k+2.4-.47*a-1.72*b-8.*c-12.*d,1.12+.61*a-.87*b+2.03*c+4.56*d,-distance)
        target=(k+2.+2.1*c,1.37+.29*a-.22*b+.72*d,.0)
        domain(s,f,loc,target,1.83-.33*c+.22*d,-2.+7*a-11*b+13*c-19*d,
              (-.38-.17*a+.19*b+.27*c-.46*d,-.14+.13*a-.17*c+.01*d),k,
              .44+.28*a+.24*b+.39*c,0 if f<5219 else 1,size=1.63)
        if f<5203:
            power=.68-.56*a+.18*(1.-t)
            rush(s,.003,pan=(power,-.012))
        elif f in (5211,5212,5219,5220,5224):rush(s,.018,pan=(.35,.026))
    else:
        x=-16.+28.*e-17.*g+14.*h+8.*j+15.*m-9*p-22*q
        y=12.+16.*e+18.*g+19.*h+13*j+51.*m+32.*p-17.*q
        z=-39.+8.*e+11.*g+7.*h-26.*j-26.*m-18.*p-4.*q
        loc=(k+x,y,z)
        target=(k+12.-3.*e+14.*h+18.*m+27*p,2.6*h,.0)
        ang=-28.+32*e+17*g+27*h-51*j-11*m+17*p-5*q
        phase=0 if f<5234 else 2 if f<5241 else 1 if f<5252 else 3
        domain(s,f,loc,target,1.6-.13*e+.29*g-.45*h+.27*j-.32*m-.21*p+.12*q,
               ang,(-.24+.37*e-.31*h+.026*p,.21-.14*e+.18*h-.21*m),k,
               1.44-.34*h+.27*m+.39*q,phase,size=2.4,haze=89+124*m)
        if f in (5226,5229,5235,5242,5246,5253,5255):
            rush(s,-.12,pan=(.177,.01))

def story(s,f):
    if f<5193:
        from resonance import story as prev
        prev(s,f)
    elif f<5259:atlas(s,f)
    else:
        from finale04 import chorus
        chorus(s,f)
if __name__=='__main__':run(story)
