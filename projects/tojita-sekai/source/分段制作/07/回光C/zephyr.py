"""A pressure front moves across the field; stems and flowers bend from the same base."""
from stage import *
import guardian as g
from guardian import Brush,X,Y,Z
rng=Random(9469)
def reedbed():
    group('25 | Flowering banks at the side of the path')
    blades=[Brush() for i in range(4)]
    heads=[Brush() for i in range(5)]
    sidecol=[paint('Tall columbine '+str(i),pal,fog=.063) for i,pal in enumerate([
           ['5c6996','758e9d','87b8a1','afd57f','bade87','ffffba'],
           ['5d5e8c','679e83','82b698','c0e58c','c2df72','fff9c9'],
           ['708094','92a59f','b6c390','deceb8','dcd4ce','fffede'],
           ['6d749e','91a693','abb995','e4dfaa','fff3d0','fffefe']])]
    for s in (-1,1):
        for i in range(54):
            x=s*rng.uniform(.72,4.9)
            y=2.34-abs(x)*rng.uniform(1.2,2.6)
            if y>.42:continue
            k=rng.choice([0,1,1,2,3,3,4])
            peak=.57+.23*cos(x*2.63-y*1.32)+.28*sin(x*.75+y*.42)
            peak=.93+.48*peak
            for j in range(17):
                r=Vector((x+rng.gauss(0,.12),y+rng.gauss(0,.14),-.008))
                p=r+Vector((rng.uniform(-.15,.1),0.,peak*rng.uniform(.48,1.02)))
                a=rng.random()*6.283
                axis=X*cos(a)+Y*sin(a)
                blades[(i+j)%3].leaf(r,p,Z.cross(axis),rng.uniform(.004,.009),axis,.035,.042,2,8)
                for z in range(6):
                    q=axis*(1. if z%2 else -1.)
                    u=r.lerp(p,.34+.091*z)
                    blades[(i+j+z)%4].leaf(u,u+q*rng.uniform(.065,.19)+Z*rng.uniform(.02,.13),
                         Z.cross(q),rng.uniform(.014,.039),Z,.047,.016,3,6)
                if j%3==0:
                    normal=(Y*.75+axis*.53+Z*rng.uniform(.1,1.)).normalized()
                    e=normal.cross(Z).normalized()
                    size=rng.uniform(.022,.056)
                    for m in range(7):
                        a=tau*(m+.2*i)/7.
                        ray=cos(a)*e+sin(a)*normal.cross(e)
                        heads[k if j%2 else 2].leaf(p,p+(ray+normal*.46)*size,ray.cross(normal),.4*size,normal,-.18*size,.1*size,3,5)
                    heads[3].ball(p,size*.26,6)
    for i,b in enumerate(blades):b.finish('Wild oats',sidecol[i])
    for i,b in enumerate(heads):b.finish('The meadow turns',g.blooms[i])

def windwave(o,mode):
    if o.type!='MESH':return
    orig=np.empty((len(o.data.vertices),3),'f')
    o.data.vertices.foreach_get('co',orig.reshape(-1))
    x,y,z=orig.T
    if mode=='bough':
        sway=np.maximum(0.,np.minimum(1.,z*.75))
        lag=.17*y
    elif mode=='grass':
        sway=np.clip(z/.34,0.,1.)*.72
        lag=.27*y+.74
    else:
        sway=np.maximum(0.,z/1.22)**1.9
        lag=.49*y
    o.shape_key_add(name='No wind')
    for i,time in enumerate([0.,.275,.5,.71,1.]):
        key=o.shape_key_add(name='Pressure '+str(i))
        j=orig.copy()
        dt=(time*5.9+.69*x+lag-.98)
        v=.5+.5*np.cos(dt)
        q=.54*np.sin(dt*1.83+z*.66)
        strength=.22 if mode=='reed' else (.152 if mode=='bough' else .145)
        speed=strength*sway*(v*1.39-.34+q*.72)
        j[:,0]-=speed
        j[:,1]+=sway*.08*np.sin(dt+.7*x)
        j[:,2]-=.13*np.abs(speed)+.025*sway*np.cos(dt+1.1*z)
        key.data.foreach_set('co',j.reshape(-1))
        for s,f in enumerate([9469,9478,9486,9493,9502]):
            if abs(s-i)>1:continue
            key.value=1. if s==i else 0.
            key.keyframe_insert('value',frame=f)
    for fc in o.data.shape_keys.animation_data.action.fcurves:
        for k in fc.keyframe_points:k.interpolation='BEZIER'

def fly():
    group('26 | The near wind brings petals')
    for j,(x0,y0,z0,x1,z1,r) in enumerate([
        (1.04,.93,1.63,.36,1.96,.021),(.69,.78,1.28,.22,1.57,.012),
        (-.59,.96,1.27,-.97,1.77,.026),(-1.58,-.82,1.28,-.34,1.67,.033),
        (.89,1.41,1.39,.32,1.88,.017),(-2.7,-1.9,1.09,-.83,1.54,.052)]):
        m=Brush()
        m.leaf(-X*r,X*r,Z,r*.61,Y,.46*r,.15*r)
        ob=m.finish('Camellia turning '+str(j),g.blooms[(j+1)%5])
        for i in range(5):
            t=i*.25
            ob.location=(x0+(x1-x0)*t+.017*sin(i+j),y0+.18*t,z0+t*(z1-z0)+.067*sin(1.3*i+j))
            ob.rotation_euler=(.71*i+j,-.38+.33*i,1.3*j+.43*i)
            f=9469+round(33*t)
            ob.keyframe_insert('location',frame=f)
            ob.keyframe_insert('rotation_euler',frame=f)

def gust():
    reedbed()
    for o in list(bpy.context.scene.objects):
        if o.name.startswith(('Wild oats','The meadow turns')):windwave(o,'reed')
        if o.name.startswith(('Timothy ','Wildflower ','Flower banks')):windwave(o,'grass')
        if o.name.startswith('Crown wash'):windwave(o,'bough')
    fly()
