"""A negative rolls off the split roundel, turns sky-side and is outflown."""
from crush import *
import crush
from functools import lru_cache

def cantilever(o,b,hand,rake,gap,sag,span,length,tint,trace):
    # A piece of delaminated sky. Its far end leads; the ragged lip remains
    # under tension until the seam runs through it. The sheet and its back
    # share a world edge but not the same impression.
    s=metres(b)
    p,r,h,n,_=camera(step(b))
    u=np.linspace(-.04,1.04,81)[None,:]
    v=np.linspace(.0,1.,19)[:,None]
    def point(v,height=0.):
        root=sin(b*5.265)
        dx=span*(u-.46)
        dy=length*(u-.39)+span*(.061*np.cos(u*5.+b)-.28*v)
        dz=hand*(gap+(u-.48)*span*rake+span*(sag*(u-.49)**2+.046*np.sin(5.5*u+.91*b))
                    +span*v*(.29+.076*np.sin(12.*u+root)))+height
        return p+dx[...,None]*r+dy[...,None]*n+dz[...,None]*h
    o.mesh(point(v),63,(b,hand,tint),gc(u,v))
    if trace:
        for j in range(trace):
            vv=np.array([[-.035-.014*j],[-.04-.014*j]])
            o.mesh(point(vv)+(h*(-hand*2.6*j)),64,(b,hand,tint),gc(u,vv))

def stream(o):
    # The bright rift rises over the western edge, is lost for an instant
    # behind the near side and appears on the open wing of the canopy.
    for r in [
     (11.33,-1,-.14,49,.46,352.,-43,4,1),
     (12.32,1,.12,65,.21,441.,231,0,0),
     (13.43,-1,.12,43,.16,385.,-114,0,3),
     (14.24,-1,-.23,32,.41,434.,95,1,1),
     (14.86,1,-.26,41,.4,287.,-147,4,0),
     (15.26,-1,.12,23,.55,199.,105,4,2),
     (15.56,-1,-.03,30,.14,294.,-110,1,0),
     (16.65,-1,.18,45,.3,365.,181,0,1),
     (17.34,-1,.37,49,.32,526.,237,4,2),
     (18.51,-1,-.16,28,.42,431.,-161,1,0),
     (19.64,1,.16,61,.39,336.,-187,0,0),
     (19.98,-1,-.045,31,.21,421.,-170,4,2),
     (20.35,-1,.19,45,.26,385.,193,0,1),
     (21.63,-1,.29,47,.16,308.,159,1,1),
     (22.41,1,-.16,35,.32,338.,130,0,0),
     (23.22,-1,.04,58,.32,384.,-73,4,3),
     (24.09,-1,-.29,51,.41,417.,-127,0,1)]:
        cantilever(o,*r)
    # Old impressions on the surface move away in perspective, not with
    # the lens. The incision lights them in succession on its way east.
    for j in range(2):
        u=np.linspace(.0,1.,278)[:,None]
        v=np.linspace(.0,1.,25)[None,:]
        s=metres(10.78)+(metres(24.62)-metres(10.78))*u
        side=1.-j*2.
        span=(295.+119.*np.sin(13.*u+side))*np.sin(u*pi)**.62
        dx=side*(31.+span*(.04+v)+54.*np.sin(5.*u))
        x=121.+374.*np.sin(3.55*u+.21)+dx
        z=-249.+195.*np.sin(3.5*u-.16)-.14*dx+.25*span*np.sin(4.*v+u*9.1)
        y= -span*.29*v
        o.mesh(spine(s)+vectors(x,y,z),65,(j,side,0),gc(s,v))

def sprint(o):
    first(o)
    cut(o,1.,10.6);cut(o,25.1,35.);outrun(o,.0,35.)
    aurora(o)
    stream(o)
    p=Mason()
    press(p,0,11)
    for a in p.blocks:
        key=a[0,6]
        if key<.53 or key>10.04:continue
        if key<1.05:
            # An unprinted field behind the two halves of the first circle.
            s=metres(key);pivot=spine(s)
            off=a[:,:3]-pivot;d=spine(s,1)
            a[:,:3]+=1.55*(off-(off@d)[:,None]*d)
        if key<1.91:a[:,7]=0 if a[0,7]!=1 else 1
        o.blocks.append(a)
    p=Mason()
    sea(p)
    for a in p.blocks:
        b=clock(a[0,6])
        if b<3.1 or 9.85<b<12.5 or b>31.72:continue
        if b<9. and a[0,5]==43:
            ang=frame(metres(b))[1]
            dx=(a[:,:3]-spine(metres(b)))@ang
            a[:,:3]+=(.39*dx)[:,None]*ang
        if b<9. and a[0,5]==44:continue
        if a[0,5]==45 and b<9.:continue
        o.blocks.append(a)
    press(o,25,33)

def build():
    o=Mason()
    sprint(o)
    return o.get()

class Race(Expanse):
    make=staticmethod(build)
    def sources(self):
        v,g,a,h=super().sources()
        v=v.replace('if(kind==61.',(here/'flurry.vert').read_text(encoding='utf8')+'else if(kind==61.',1)
        g=g.replace('if(mode==61.',(here/'flurry.frag').read_text(encoding='utf8')+'else if(mode==61.',1)
        v=v.replace('2.01*b+.117','1.78*b-.053').replace('22.*tear+5.*','20.*tear+2.*').replace('12.+r*6.', '7.+r*2.')
        g=g.replace('if(mode==3.)c=', 'if(mode==2.){c=mix(c,indigo,.49*(1.-smoothstep(.62,.91,r)));c+=vec3(.45,.89,.99)*exp(-34.*abs(v));}if(mode==3.)c=')
        g=g.replace('if(ahead>520.)discard;', 'if(ahead>520.||offset>381.)discard;').replace('c=mix(c,cloud,.07+.56', 'c=mix(c,cloud,.05+.32')
        g=g.replace('if(mode>=50.&&mode<=53.){','if(mode>=50.&&mode<=53.){ if(u-metres>610.+smoothstep(6.,11.,beat)*2000.)discard;')
        g=g.replace('if(ahead>357.||offset<-242.)', 'if(ahead>271.||offset<-242.)')
        return v,g,a,h
if __name__=='__main__':test(Race)
