"""Begin on the current 01+02 lock; F3375..3449 are formatted from its actual stream."""
from emboss import *
import sys
sys.path.append(str(HERE.parent))
from slip import existing,previous,mask,registered
from PIL import Image

class Coast:
    def __init__(self,s):
        head=existing('01','margin').split('vec3 stone(')[0]
        ocean=existing('04_3','ocean').split('float aperture;')[0]
        dock=existing('04','dock')
        if getattr(s,'edition',False):
            dock=dock.replace('void cradle(){', 'float carrierInk=0.; void cradle(){').replace(
                '// The fork', 'float seat=hullStop;\n // The fork').replace(
                '// An offset', 'bool fork=hullStop<seat; float seat2=hullStop; float slide=2.17*e(3472.,3478.);ho.x-=slide;\n // An offset').replace(
                '// A massive near', 'ho.x+=slide;\n // A massive near').replace(
                '// A shaped', 'carrierInk=(fork&&hullStop==seat2)?2.:1.;\n // A shaped').replace(
                'hullStop=t;\n }\n}', 'hullStop=t;carrierInk=3.;\n }\n}')
            assert 'carrierInk=3.' in dock
        dock=dock.replace('vec2 q=p-ctr;', '''
            float swell=e(3454.,3489.);
            float wind=e(3478.,3505.);
            arc-=.16*swell+.21*wind;
            radius-=1.41*swell+3.73*wind;
            y-=.26*swell+.57*wind;
            ctr+=vec2(-126.*swell-92.*wind,33.*swell+43.*wind);
            x=vec3(cos(arc),0.,-sin(arc)); z=vec3(sin(arc),0.,cos(arc));
            vec2 q=p-ctr;''').replace('return hullColor;','surfaceHit=true;return hullColor;')
        feature='\n#define INLAY\n' if getattr(s,'edition',False) else ''
        code=head+'\nbool surfaceHit=false; uniform sampler2D spineMap,hullMap,bay,clouds;\n'+ocean+dock+feature+(HERE/'intake.frag').read_text('utf8')
        vs='#version 330\nout vec2 uv; void main(){ uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.); gl_Position=vec4(uv*2.-1.,0.,1.);}'
        p=self.p=s.c.program(vertex_shader=vs,fragment_shader=code)
        self.va=s.c.vertex_array(p,[])
        shape=(round(s.dims[0]*1.43),round(s.dims[1]*1.58))
        self.fb=s.c.framebuffer([s.c.texture(shape,4)])
        self.slots=[s.proof]
        p['registerMap'].value=0
        def bind(key,im,mip=True):
            if key not in p:return
            t=s.c.texture(im.size,len(im.getbands()),im.tobytes())
            t.repeat_x=t.repeat_y=False
            if mip:
                t.build_mipmaps()
                t.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            p[key].value=len(self.slots)
            self.slots.append(t)
        for n,rel in [('bay','02/Final02/Art/Bay'),('cliff','02/Final01/Art/breach'),('hullMap','02/Final04/Art/Hull')]:
            bind(n,Image.open(R/(rel+'.png')).convert('RGB'))
        bind('spineMap',registered('Spine'))
        bind('typeMap',mask(),False)
        if 'shoulders' in p:
            p['shoulders'].value=len(self.slots)
            self.slots.append(s.tex('Shoulder'))
        s.texture['wharf']=self.fb.color_attachments[0]
    def show(self,s,f):
        s.pull()
        self.p['f'].value=float(min(f,3483))
        if 'shoulders' in self.p:
            self.p['inverseCel'].write(np.ascontiguousarray(np.linalg.inv(portrait(f)).T,dtype='f'))
        for j,tx in enumerate(self.slots):tx.use(j)
        self.fb.use()
        self.va.render(gl.TRIANGLES,vertices=3)
        if f<3481:s.start('e6f7ff')
        else:atlas(s,f)
        if getattr(s,'edition',False) and f>=3483:
            # Three registration marks share the final live perspective, then travel independently.
            pose=portrait(f)
            axis=np.linalg.norm(pose[:2,0])
            angle=math.atan2(pose[1,0],pose[0,0])
            for i,x,y,r in [(1,1.29,-1.73,-3),(2,2.02,.13,-12),(3,.57,2.08,12)]:
                t=soft(f,3484 if i!=1 else 3485,3488 if i!=1 else 3489)
                if t>=1.:continue
                s.draw('wharf',T(x*t,y*t)@Z(r*t),'white',13,
                       (.015,-.605,.078,0.),mode=93,prop=(i,*pose[:2,3],angle),
                       fx=(axis,),second='Shoulder')
            return
        a=soft(f,3481,3493)
        b=soft(f,3485,3496)
        s.draw('wharf',T(-.86*b,-2.45*b,-.14*a)@Z(-16*b),'white',13,
               (.015,-.605,.078,2.68*a),(.13*a,),mode=83,prop=(a,))

def context(s,f):
    if 'previous' not in s.texture:s.texture['previous']=s.c.texture(s.dims,3)
    if s.cache.get('next')!=f:s.cache['old']=previous(f,s.dims)
    s.texture['previous'].write(next(s.cache['old']))
    s.cache['next']=f+1
    s.start('0e0e1c')
    s.draw('previous',S(W,1),'white',mode=79)

def portrait(f):
    a=out(f,3484,3495,2)
    b=roll(f,3496,3505,3)
    return T(-.68+.43*a-.43*b,-.17+.19*a+.19*b)@Z(-6+10*a-12*b)@S(2.44-.37*a+.43*b)@S(1,.5625)

def atlas(s,f):
    t=cut(f,3481,3505)
    a=out(f,3484,3495,2)
    b=roll(f,3496,3505,3)
    s.start('edeae2')
    s.bg('Bay','bay',angle=-8+11*a,x=.15*t)
    s.flat('citadel',-1.01-.42*t,.47-.61*a,4.06,'jade',angle=6+9*t)
    s.flat('bank',-.71-.37*t,.99-.16*a,3.07,'milk',angle=171+9*t)
    s.pull()
    s.bg('vapor','fff5c5 ffc671 ff513e be046c',angle=-141+32*t)
    s.draw('district',T(-1.38+.44*t,1.14-.28*a)@Z(31+21*t),'rose',3,(3.06,3.64,1.45,.58),(.12,.07,.22,.63))
    s.flat('pipes',.03+.78*t,-1.94+.67*a-.45*b,5.6,'cedar',angle=-17+21*t)
    s.draw('Chasm',T(1.92,-1.47+.22*a)@Z(9+10*t)@S(1.95,.81),'royal',mode=44,prop=(.27,.36,.963,.05))
    m=portrait(f)
    q=m@S(1,1/.5625)
    glint=q@T(.555,.106)@Z(-12+12*t)
    s.draw('flume',glint@T(0,.143)@S(.407,.229),'052951 007278 acf495 fff79f',mode=85)
    s.draw('lift',T(.027,-.014)@m,'ff1944')
    s.draw('lift',T(-.013,.006)@m,'ffeda5')
    s.draw('Shoulder',m,'041440 081059 0352cc fffabd',mode=84,second='proof')

def air(s,f):
    atlas(s,f)
    if 'coast' not in s.cache:s.cache['coast']=Coast(s)
    s.cache['coast'].show(s,f)

def turnleaf(s,f):
    a=soft(f,3466,3494)
    b=roll(f,3481,3505,2)
    c=out(f,3483,3495,2)
    t=cut(f,3464,3505)
    s.start('ffe699')
    s.bg('Azure','110d50 051fb3 5ecdff ffebbd',angle=-6+23*a-21*b,x=.35*t)
    s.flat('flume',-.42+.34*t,-1.29+1.01*c,4.23,'jade',angle=-11+17*t)
    s.flat('citadel',-.19+.81*t,1.26-.56*c,6.11,'pollen',angle=198-23*t)
    s.sheet(True)
    for i,(sign,stock,obverse,verso) in enumerate([
             (1,'royal','vapor','flume'),(-1,'sea','Bay','citadel')]):
        j=soft(f,3468+3*i,3494+4*i)
        h=roll(f,3486+4*i,3507,2)
        lift=2.54-2.48*j-1.46*h
        m=T(.04,.109-.05*b,.1)@Z(sign*(-4+11*j+18*b))@Y(-9+16*j)
        s.draw(obverse,m,stock,12,(2.86,2.36,lift,.409+.053*i),
               (.94-.41*b,sign,2.61+.47*j,1.39*h),mode=80,prop=(sign,),second=verso)
    s.sheet()
    if 'coast' not in s.cache:s.cache['coast']=Coast(s)
    s.cache['coast'].show(s,f)

def lead(s,f):
    if f<3450:context(s,f)
    elif f<3497:air(s,f)
    elif f<3505:atlas(s,f)
    elif f<3559:wagon(s,min(f,3553),soft(f,3553,3559))
    elif f<3621:pressure(s,f)
    else:revised(s,f)

if __name__=='__main__':run(lead)
