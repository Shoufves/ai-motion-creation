"""Original 02 optics/berth with an independent local coordinate system for the launch."""
from air import existing,registered,Image,gl,R,HERE,W,mask,S

def source(unmanned=False):
    header=existing('01','margin').split('vec3 stone(')[0]
    ocean=existing('04_3','ocean').split('float aperture;')[0]
    quay=existing('04','dock')
    parts=(HERE/'moor.frag').read_text('utf8').split('// --')
    assert len(parts)==6
    def sub(old,new):
        nonlocal quay
        assert quay.count(old)==1,old
        quay=quay.replace(old,new)
    if unmanned:
        shell,print_face,rail,shine=(HERE/'counterweight.frag').read_text('utf8').split('// --')
        opening,old=parts[0].split('vec3 block(){')
        exposure,tail=old.split('vec4 expose(')[1].split('float pos=')
        # Retain the same local origin, foil shader, refractory edge and release.
        parts[0]=opening+shell+'\nvec4 expose('+exposure+print_face+'\n float front='+tail.split('float front=')[1]
        parts[0]=parts[0].replace('float open=e(3711.,3717.);','float open=e(3712.,3717.);')
        parts[0]=parts[0].replace('vec4 inner=crop(printGirl,','vec4 inner=f<3713.?vec4(0.):crop(printGirl,')
        parts[1]=parts[1].split(' if(f>=3543.')[0]+rail
        parts[2]=parts[2].replace('lift();','sleeve();')
        parts[3]=parts[3].replace('y=3.11+.151*e(3545.,3578.);','y=2.534+.169*e(3545.,3578.);')
        parts[3]=parts[3].replace('arc=.074+.17*stored;', 'arc=.091+.112*e(3575.,3648.);')
        parts[3]=parts[3].replace('radius=3.627-.277*stored;', 'radius=3.66-.241*e(3577.,3647.);')
        sub('return mix(reflection,paper,ice*.79);',shine+'\n return mix(reflection,paper,ice*.79);')
        ocean+='\nuniform sampler2D flowerPrint,seaPrint,skyPrint;\n'
    sub('void cradle(){',parts[0]+'\nvoid cradle(){')
    sub('section(-2.97,-.93,.901,1.21,-1.881,-1.396,2);',parts[1])
    sub('// An offset','float jaw=1.29*e(3691.,3701.); ho.y+=jaw;\n // An offset')
    sub('// A massive near','ho.y-=jaw;\n // A massive near')
    sub('// A shaped matte',parts[2]+'\n // A shaped matte')
    sub('hullColor=over(hullColor,cel);','hullColor=over(hullColor,expose(cel,hit.xy,layer));')
    sub('vec2 q=p-ctr;',parts[3]+'\n vec2 q=p-ctr;')
    sub('cradle();\n if(hullStop','cradle();\n '+parts[4]+'\n if(hullStop')
    return header+'\nuniform sampler2D spineMap,hullMap,bay,reach,shoulder,etch,printGirl;\n'+ocean+quay+parts[5]

class Berth:
    def __init__(self,s,unmanned=False):
        vs='#version 330\nout vec2 uv;void main(){uv=vec2(gl_VertexID==1?2.:0.,gl_VertexID==2?2.:0.);gl_Position=vec4(uv*2.-1.,0.,1.);}'
        p=self.p=s.c.program(vertex_shader=vs,fragment_shader=source(unmanned))
        self.va=s.c.vertex_array(p,[])
        self.fb=s.c.framebuffer([s.c.texture(s.dims,4)])
        self.slots=[]
        def bind(key,im,mip=True):
            if key not in p:return
            t=s.c.texture(im.size,len(im.getbands()),im.tobytes())
            t.repeat_x=t.repeat_y=False
            if mip:
                t.build_mipmaps()
                t.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
                t.anisotropy=4
            p[key].value=len(self.slots)
            self.slots.append(t)
        for n,rel in [('bay','02/Final02/Art/Bay'),('cliff','02/Final01/Art/breach'),('hullMap','02/Final04/Art/Hull')]:
            bind(n,Image.open(R/(rel+'.png')).convert('RGB'))
        bind('spineMap',registered('Spine'))
        if not unmanned:bind('reach',registered('windD_quiet'))
        bind('typeMap',mask(),False)
        for n,key in [('shoulder','Shoulder'),('etch','citadel'),('printGirl','windD_high'),
                      ('flowerPrint','bloom'),('seaPrint','Bay'),('skyPrint','morning')]:
            if n not in p:continue
            p[n].value=len(self.slots)
            self.slots.append(s.tex(key))
        s.texture['embankment']=self.fb.color_attachments[0]
    def show(self,s,f):
        self.p['f'].value=float(f)
        for i,t in enumerate(self.slots):t.use(i)
        self.fb.use()
        self.va.render(gl.TRIANGLES,vertices=3)
        s.start('edfaff')
        s.draw('embankment',S(W,1),'white',mode=79)

def roadstead(s,f):
    if 'mooring' not in s.cache:s.cache['mooring']=Berth(s)
    s.cache['mooring'].show(s,f)
