"""City, inverted. First half of the central movement."""
from foundry import *
from release import porcelain
from helio import heliograph
pal.update({
    'pole':'080f37 3b25cd 40dae4 fffec2',
    'pollen':'280f57 fc1553 ff8517 fff273',
    'royal':'030933 3026c2 864cfa e5a5e1',
    'milk':'ffa032 fff777 fff8c8 fffcf4',
    'chalkred':'fff8b9 fb4455 c6063c 23072f',
    'peacock':'120839 0b2484 04c692 a2ff8f',
    'lake':'241162 8b42ce ff22a3 ffc57c',
    'cedar':'080623 1e114b 38249f 735df8',
    'porcelain':'0c1044 7472c3 e8dad3 fffff4',
    'silk':'ffeac9 e02578 411365 080721',
})
def miniature(s,m,pink=False,glow=.6):
    s.draw('globule',m,'pollen' if pink else 'pole',mode=52,second='proof',prop=(.018*glow,-.04))
def miniature_floor(s,f):
    j=out(f,3788,3794,3)
    v=roll(f,3796,3801)
    t=cut(f,3788,3801)
    s.start('fcd75f')
    s.bg('ether','fbe6bf fff9d3 fffff4 92eef2',angle=182)
    water=-.34+.38*j+.16*v
    s.draw('pipes',T(.33-.29*j,1.46-.57*j+.35*v)@Z(177+3*j)@S(2.91,1.31),'royal')
    s.draw('pipes',T(-.12+.31*j,-1.32+.96*j)@Z(-2+2*j)@S(2.9,1.31),'pollen',mode=53,prop=(water,0,-1))
    s.flat('spill',.42,-.74+.23*j,5.39,'lake',angle=-4*j,height=.77,mode=53,prop=(water,0,-1))
    s.flat('Bay',0,water,4.36,'080623',height=.04+.22*v,mode=17)
    s.flat('Bay',0,water+.014,3.78,'ffbe23',height=.026+.08*v,mode=17)
    h=.29-.226*j-.057*v
    m=T(-.09+.09*j,water+h+.054)@Z(181-4*v)@S(1.5*h,h)
    s.draw('Decision',m,'150d40')
    s.draw('brine',T(.29,water-.04)@S(1.69,.06),'sun')
    if f>=3794:
        l=out(f,3794,3799,3)
        s.pull()
        s.bg('fluting','cedar',angle=28)
        s.draw('pipes',T(.52,-1.48+.41*l)@Z(-8)@S(3.,1.35),'pollen')
        s.draw('fluting',T(-.06,.05)@Z(-4-10*l)@S(2.81-1.79*l,2.09-1.39*l),'sun',mode=64,second='proof')

def latch(s,f,glass=False):
    a=out(f,3801,3806)
    b=out(f,3814,3819)
    v=roll(f,3821,3827,3)
    t=cut(f,3801,3827)
    flow=soft(f,3805,3815) if glass else 0.
    x=-.19+.31*a+.11*flow
    y=-.02+.09*b+.12*flow
    s.start('071134')
    s.bg('plinth','royal',angle=38-9*a)
    s.flat('pipes',0,.47,4.66,'porcelain',angle=180-14*a)
    s.flat('pipes',0,-.43,4.01,'pollen',angle=-14*a)
    s.flat('Drift' if glass else 'Decision',.08,.08,.83,'fffadf',angle=177-9*t)
    s.flat('Bay',-.34,-.37,3.75,'milk',angle=-11,mode=17,height=.023)
    s.pull()
    if f<3814:
        s.bg('fluting','pollen',angle=-17+36*a+18*flow,x=-.25*flow)
        s.draw('gallery',T(.13,-.07)@Z(-16+16*a)@S(2.4,1.35),'milk',mode=58,prop=(-.62+.43*flow,.14,.67,.63))
        m=T(x-.14,y-.11)@Z(-17+12*a-6*flow)
        porcelain(s,m,3.13+.38*a,.22)
        # Inverted pipes in the broadside of the drive.
        h=m@T(-.64,-.041)@Z(-8+11*a)@S(.53,.34)
        s.draw('fluting',h,'sun',mode=74 if glass else 64,second='proof',prop=(1.63-3.21*soft(f,3806,3814),))
        s.draw('pipes',T(1.45-.33*flow,.87-.34*flow)@Z(169-24*a)@S(1.96,.88),'cedar')
        if glass:
            g=soft(f,3801,3812)
            s.draw('brine',T(2.2-4.78*g,.68-1.07*g)@Z(19+7*a-10*g)@S(1.04-.62*g,.042),'light')
        else:
            s.draw('brine',T(1.17,.32)@Z(16+7*a)@S(1.21,.056),'light')
    else:
        s.bg('vapor','cedar',angle=-37+16*b)
        s.flat('pipes',.14,-1.27+.52*b,5.62,'pollen',angle=21-9*b)
        s.flat('pipes',-1.97+.37*b,.63,4.08,'royal',angle=-118+7*b)
        m=T(-.77+.81*b,.18-.26*b)@Z(29-26*b-6*v)@S(.76+.18*b+.93*v,1.07+.34*b+1.32*v)
        s.draw('fluting',m@S(1.53,.76),'pollen',mode=64,second='proof')
        s.draw('pipes',T(2.33-.15*b,.011)@Z(84+19*b)@S(2.71,1.221),'sun')
        s.draw('brine',T(1.61-.14*t,.27)@Z(62-5*t)@S(1.93,.41),'pollen')
def stop(s,f):
    a=out(f,3827,3832)
    b=roll(f,3830,3838,3)
    s.start('fe1f53')
    s.bg('fluting','cedar',angle=17+22*a)
    s.draw('pipes',T(-.91,-.62)@Z(54+12*a)@S(2.31,1.039),'lake')
    s.draw('pipes',T(1.12,.58)@Z(244+12*a)@S(2.37,1.066),'porcelain')
    s.pull()
    s.bg('gallery','pollen',angle=21-22*a)
    m=T(.13-.22*a,.18-.27*a)@Z(25-39*a)
    s.draw('fluting',m@S(1.7+.37*a+1.08*b,1.08+.41*a+1.13*b),'sun',mode=62,second='proof')
    s.draw('fluting',m@T(1.61+1.77*b,.03)@Z(32+13*a)@S(.26,2.3),'milk',mode=31,prop=(.04,))
    s.draw('fluting',m@T(-1.43-.66*b,.04)@Z(19+11*a)@S(.31,2.3),'royal',mode=31,prop=(1.,))

def chime(s,f):
    sweep(s,f)
    if 3858<=f<3871 or 3884<=f<3897:
        neg=f>=3884
        a=out(f,3884 if neg else 3858,3889 if neg else 3863)
        b=roll(f,3891 if neg else 3866,3897 if neg else 3871)
        s.pull()
        if not neg:
            s.bg('fluting','331680 8a39d7 e42695 ffb75f',angle=31-8*a)
            s.draw('pipes',T(.72+.27*a,.13)@Z(143-15*a)@S(3.74,1.68),'pollen')
            s.draw('pipes',T(.31,-.51)@Z(-33+7*a)@S(3.38,1.52),'cedar')
            m=T(-.28-.19*a+.76*b,.35-.52*a+.28*b)@Z(-78+20*a+39*b)@S(.88+.12*a+1.42*b,1.29+.12*a+2.04*b)
            s.draw('fluting',m@S(1.33,1.54),'sun',mode=62,second='proof')
        else:
            s.bg('gallery','milk',angle=-11+23*a)
            s.draw('pipes',T(.26,.59)@Z(176+22*a)@S(2.6,1.17),'pollen')
            s.draw('pipes',T(-.71,-.66)@Z(-12-19*a)@S(2.97,1.34),'lake')
            m=T(.47-.34*a,.18-.17*a)@Z(-162+16*a+34*b)@S(.93+.26*a+1.49*b,1.32+.36*a+2.17*b)
            s.draw('fluting',m@S(2.07,1.31),'sun',mode=62,second='proof')
    if f>=3897:
        a=out(f,3897,3903)
        b=roll(f,3901,3907,3)
        s.pull()
        s.bg('plinth','milk',angle=178-7*a)
        s.draw('pipes',T(.46,1.01+.81*b)@Z(174)@S(3.17,1.43),'cedar')
        s.draw('pipes',T(-.47,-1.17-.75*b)@Z(-18)@S(3.22,1.45),'pollen')
        w=2.41-1.11*a-1.13*b
        miniature(s,T(.14-.14*a,.08-.17*b)@Z(-121+103*a+18*b)@S(w,w*1.41))
def bellglass(s,f):
    t=cut(f,3907,3928)
    a=out(f,3911,3915)
    b=out(f,3920,3923)
    c=out(f,3924,3928)
    s.start('ebe9cc')
    s.bg('vapor','royal',angle=-9-23*t)
    s.flat('pipes',0,-.38,5.13,'sun',angle=14)
    s.pull()
    s.bg('gallery','f8d3ac ffe8bd fff1ce fff9dc',angle=180-t*4.)
    s.draw('pipes',T(0,1.19-.095*a+.11*c)@Z(180)@S(3.02,1.36),'cedar')
    s.draw('pipes',T(.41,-1.35+.12*b-.19*c)@S(3.16,1.42),'pollen')
    x=.011+.07*sin(t*4.)
    y=.39-.29*a-.29*b-.21*c
    m=T(x,y)@Z(-5+7*t)@S(.21+.15*c,.29+.22*c)
    miniature(s,m,True)
    for i,d in enumerate([a,b,c]):
        if d<.001:continue
        u=[.54,.24,-.038][i]
        gild=i==2 and getattr(s,'edition',False)
        width=.088 if gild else .066
        s.flat('globule',x-.015+.06*i,u,width*d,['fe2150','230968','ef7105' if gild else 'ffa21a'][i],angle=-6,height=width*1.38*d)
        s.draw('pipes',T(0,y-.32-.29*c-.007*i)@Z(0)@S(.44+d*.67,.052+.035*d),['sun','lake','pole'][i],3,(.2,2.81,1.05,.35),(.13,.09,.088,.11))

def organ(s,f):
    if f<3788:heliograph(s,f)
    elif f<3801:miniature_floor(s,f)
    elif f<3827:latch(s,f)
    elif f<3838:stop(s,f)
    elif f<3907:chime(s,f)
    else:bellglass(s,f)
if __name__=='__main__':run(organ)
