"""Suspended aqueduct. +Y is down; 3.25 separates the two walkable decks."""
from binding import *
from PIL import ImageOps
from dew import Loom,arr
from math import cos,sin,pi
from lens import cam,pose,petal
import score
import press

def structure():
    g=Loom()
    def box(a,b,k):
        x,y,z=a
        u,v,w=b
        g.beam((x,(y+v)/2,(z+w)/2),(u,(y+v)/2,(z+w)/2),v-y,w-z,k)
    def elbow(x,y,z,h,s,depth,r,k):
        # Broad, flanged ceramic knees under the old ice channel.
        def ring(u,v):
            ang=(.5*pi)*u
            return x+0.*u, y+h*(1-np.sin(ang)), z+s*(1-np.cos(ang))
        for side in [-1,1]:
            def face(u,v):
                a=.5*pi*u
                return x+side*depth*.5, y+h-(h+r*v)*np.sin(a),z+s-(s+np.sign(s)*r*v)*np.cos(a)
            g.surface(36,1,face,k)
        for i in (0,1):
            def arc(u,v):
                a=.5*pi*u
                return x+(v-.5)*depth, y+h-(h+r*i)*np.sin(a),z+s-(s+np.sign(s)*r*i)*np.cos(a)
            g.surface(36,1,arc,1 if not i else 3)
    def shrubs(x,y,z,L,h,s=1,k=9):
        g.surface(6,2,lambda u,v:(x+.136*np.sin(u*3.),y-h*(1.-v),z+s*(u-.5)*L),k)

    # A deep ribbed facade, carved service arches and hanging garden bays.
    for x,y,z,size in [(-13.4,-3.8,20.64,1.86),(-21.2,-14.,-6.81,1.61),(-8.8,6.06,6.53,1.26)]:
        box((x-1.4*size,y-1.43,z-2.9*size),(x,y+39,z+2.9*size),4)
        box((x-.21,y-1.48,z-3.27*size),(x+.47,y+37,z-1.97*size),6)
        box((x-.31,y-.72,z+1.38*size),(x+.23,y+34,z+2.42*size),2)
        for i in range(3):
            top=y+size*(i*5.5)
            box((x-2.5,top,z-3.4*size),(x+.89*size,top+.24*size,z+3.87*size),3)
            box((x-.07,top+.22*size,z-3.4*size),(x+.77*size,top+.773*size,z+3.87*size),1)
            elbow(x+.532,top+.99*size,z-1.914*size,3.92*size,3.32*size,.416,.218*size,7)
            if i==0:shrubs(x+.495,top,z+1.14*size,3.97*size,1.32*size,1,10)
    # Spandrel underneath the walkway: an interrupted arch, not a gap on a map.
    for x in (2.787,3.292):
        elbow(x,-2.76,4.04,4.86,4.47,.144,.168,7)
        elbow(x,-2.801,4.19,4.11,4.13,.064,.066,2)
        g.beam((x,-2.84,3.79),(x,-2.84,8.49),.091,.17,1,(0,1,0))
        g.beam((x,-2.874,3.74),(x,-2.874,8.46),.12,.044,3,(0,1,0))
        for z,h in [(5.73,.831),(6.67,.318),(7.49,.153)]:
            box((x-.055,-2.849,z-.08),(x+.055,-2.788+h,z+.08),1)
    # White coping ends in an exposed joint and a hanging inspection pennant.
    box((2.669,-3.211,8.236),(3.452,-2.738,8.416),5)
    box((2.692,-2.934,8.413),(3.42,-2.801,8.628),8)
    for x in [2.779,2.94,3.18,3.33]:
        g.line((x,-2.912,8.38),(x+.03,-2.956,8.8+.04*sin(x*43)),.027,6)
    g.line((3.477,-2.871,7.08),(3.477,-2.871,8.5),.031,1)
    for z in (7.12,8.31):g.line((3.324,-2.871,z),(3.507,-2.871,z),.037,3)
    for z,L,span,k in [(7.19,1.21,.129,12.1),(7.51,1.62,.224,11.34),(7.89,.812,.081,12.25)]:
        g.surface(11,32,lambda u,v:(3.48+.017*np.cos(9.*u+v*3.),-2.863+L*v,z+span*(u-.5)),k)
    # Lower walkway cradle and its shadowed return.
    box((2.77,.32,8.62),(3.31,21.,9.13),2)
    box((2.78,.31,12.61),(3.36,27.,13.19),4)
    for x in [2.8,3.28]:
        elbow(x,.57,9.93,4.1,2.83,.11,.183,3)
        elbow(x,.55,12.92,2.84,2.78,.102,.144,6)
        g.beam((x,.421,8.621),(x,.421,15.69),.104,.146,1,(0,1,0))
    # Nursery suspended alongside the lower path, carried by an open barrel vault.
    box((.42,.038,8.74),(2.712,.282,11.46),7)
    box((.58,.279,8.81),(2.717,.592,11.38),1)
    box((.22,.0,8.68),(.56,22.,9.38),4)
    box((.33,.0,10.68),(.82,22.,11.34),6)
    for z in (8.93,10.83):
        g.beam((.54,2.57,z),(2.432,.319,z),.181,.24,3)
    for x,z,L,h in [(1.,9.735,1.66,.68),(1.426,10.663,1.417,.806),(2.171,9.62,1.429,.386),(1.82,9.064,.735,.453)]:
        shrubs(x,.06,z,L,h,1,10)
        g.surface(9,2,lambda u,v:(x-.08+(u-.5)*L*.674,.06-h*(.91-v),z+.042),9)
        g.surface(12,9,lambda u,v:(x-.174+(u-.5)*L*.74,.061-h*(.35+.17*np.sin(pi*v)),z+(v-.5)*L*.61),10)
    # The mouth of a seeded trough. Its arch opens over the real path.
    spring=1.36
    for z in (9.032+spring,9.411+spring):
        for b in (-1,1):
            for i in (0,1):
                def face(u,v):
                    t=pi*u
                    return 3.55-(1.442+.186*v)*np.cos(t),-.024-(1.84+.182*v)*np.sin(t),z+.052*b
                def under(u,v):
                    t=pi*u
                    return 3.55-(1.442+.186*i)*np.cos(t),-.024-(1.84+.182*i)*np.sin(t),z+.052*(2*v-1)
                if i==0:g.surface(56,2,face,7)
                if b==1:g.surface(56,2,under,1 if not i else 3)
            x=3.55+1.54*b
            box((x-.123,-.117,z-.114),(x+.123,23.,z+.114),2)
    box((1.84,-2.257,8.823+spring),(5.258,-1.981,9.65+spring),6)
    box((1.77,-2.322,8.77+spring),(5.314,-2.242,9.79+spring),3)
    for x in (2.616,4.486):
        box((x-.092,-2.1,9.01+spring),(x+.103,-1.34,9.429+spring),1)
    # One continuous bank of rambling plants, with openings through the coping.
    for x,w,h,d in [(2.35,1.06,.438,.29),(2.91,.823,.367,.36),
                    (3.33,.79,.224,.47),(4.135,.538,.213,.23),(4.705,.87,.64,.43)]:
        def crown(u,v):
            slope=.68+.306*np.sin(pi*u*1.13+.805*x)
            return x+w*(u-.5),-2.255-h*slope*(1.-v),8.81+spring+d+.085*np.cos(2*pi*u)
        g.surface(18,6,crown,9)
        g.surface(18,11,lambda u,v:(x+w*(u-.5),-2.303-h*(.096+.29*np.sin(pi*u))*np.sin(pi*v),
                                    8.765+spring+.723*v+.051*np.sin(11.*u+x)),10)
    for x,w,h in [(2.12,.51,.415),(2.608,.81,.259),(2.78,.56,.648),(3.191,.47,.491),
                   (4.207,.561,.174),(4.574,.636,.372),(4.785,.42,.721)]:
        g.surface(18,8,lambda u,v:(x+.14*np.sin(2.68*v+x*4.)+w*(u-.5),-2.294+h*(1.-v)*(.61+.421*np.sin(pi*u)),
                                      8.734+spring+.035*np.sin(pi*u-v*1.78)-.09*(1.-v)),10)
    return arr(np.concatenate(g.data))

def image(name):
    if name=='plume':return E.sole.stock('windD_spindrift').convert('L').crop((201,379,1486,544))
    if name=='organ':return Image.open(E.REVIEW/'E_Organ.png')
    if name=='cliff':return Image.open(E.ART/'breach.png')
    if name=='mural':return press.cloud()
    if name=='flower05':return lookout.sunlight.transmission().convert('RGB')
    if name=='petal05':return press.load('petal1').convert('RGBa')
    folder='Final04' if name in ['Hull','Depth','Spine'] else 'Final03' if name in ['Aquifer','Orchard'] else 'Final02'
    return Image.open(SOURCE/'02'/folder/'Art'/(name+'.png'))

class Print:
    def __init__(self,width):
        self.w=width
        self.size=(width,width*9//16)
        self.ss=2 if width>=1080 else 1
        res=tuple(k*self.ss for k in self.size)
        ctx=self.ctx=gl.create_standalone_context(require=330)
        self.slots={}
        def link(p,key,value):
            if key not in p:return
            if isinstance(value,str):
                im=image(value)
                if im.mode not in ('RGBa','RGBA'):im=im.convert('RGB')
                tx=ctx.texture(im.size,len(im.getbands()),im.tobytes())
                tx.build_mipmaps()
                tx.filter=(gl.LINEAR_MIPMAP_LINEAR,gl.LINEAR)
            else:tx=value
            tx.repeat_x=tx.repeat_y=False
            slot=len(self.slots)
            self.slots[slot]=tx
            p[key].value=slot
        def src(file):return (HERE/file).read_text(encoding='utf8')
        self.first=q=ctx.program(vertex_shader=src('span.vert'),fragment_shader=src('span.frag'))
        for k,key in [('stone','Hull'),('bank','Chasm'),('wood','Depth'),('lichen','Aquifer'),('court','Orchard')]:link(q,k,key)
        self.vi=ctx.vertex_array(q,[(ctx.buffer(structure().tobytes()),'3f 3f 3f','xyz','normal','sty')])
        depth=ctx.depth_texture(res)
        depth.compare_func=''
        depth.filter=(gl.NEAREST,gl.NEAREST)
        span=ctx.texture(res,4)
        self.stage=ctx.framebuffer([span],depth)
        core=(PART2/'正式01/margin.glsl').read_text(encoding='utf8').split('vec3 figureAt(')[0]
        frag=core+'\nuniform sampler2D organ,plume;\nfloat portEdge;\n'+E.read(PART2/'验证D','runoff').split('vec3 airD')[0]
        frag+=E.read(PART2/'正式02','snowlight')+E.read(PART2/'正式04','vane')+src('crossing.glsl')+src('letterpress.glsl')
        self.final=p=ctx.program(vertex_shader=lookout.sunlight.VERT,fragment_shader=frag)
        self.va=ctx.vertex_array(p,[])
        for k,t in [('flower05','flower05'),('plume','plume'),('organ','organ'),('mural','mural'),('cliff','cliff'),('rock05','Chasm'),('petal05','petal05'),('aqueduct',span),('zbuffer',depth)]:link(p,k,t)
        self.type=ctx.texture((1600,900),4)
        link(p,'typeMap',self.type)
        self.output=ctx.framebuffer([ctx.texture(res,4) for _ in range(2)])
    def frame(self,f):
        assert 1575<=f<1846
        eye,m,lens=pose(cam(f))
        seed=petal(f)
        for p in (self.first,self.final):
            p['f'].value=f
            p['eye05'].value=tuple(eye)
            p['axes05'].write(arr(m.T).tobytes())
            p['lens05'].value=tuple(lens)
        self.final['focus05'].value=tuple(cam(f)[:3])
        self.final['seed05'].value=tuple(seed[:3])
        self.final['drift05'].value=tuple(seed[3:])+(max(.0,np.log2(388./(seed[3]*cam(f)[-1]*self.w/1600.))),)
        self.type.write(paint(f))
        for j,tex in self.slots.items():tex.use(j)
        self.stage.use()
        self.stage.clear(depth=1.)
        self.ctx.enable(gl.DEPTH_TEST)
        self.vi.render()
        self.ctx.disable(gl.DEPTH_TEST)
        self.output.use()
        self.va.render(vertices=3)
        result=[]
        for j in range(2):
            raw=self.output.read(attachment=j,components=4,alignment=1)
            if self.ss>1:
                raw=cv.resize(np.frombuffer(raw,'u1').reshape(self.size[1]*self.ss,self.size[0]*self.ss,4),self.size,interpolation=cv.INTER_AREA).tobytes()
            result.append(raw)
        return result
def paint(f):
    if not 1575<=f<1774:return score.paint(f)
    out=Image.new('RGBA',(1600,900))
    # Original gates and type, recomposed in the negative space off the lip.
    for i,x,y,w,h,fade,gap,dx,dy in [
         (16,86,65,231,270,22,0,-62,0),(17,351,143,168,168,18,0,0,-49),
         (18,550,207,219,166,14,0,81,0),
         (19,73,384,274,274,14,0,0,58),(20,373,507,81,81,15,98,0,0),
         (21,373,607,81,81,18,98,0,0),(22,358,712,109,109,16,143,0,27),
         (23,82,197,112,112,18,121,31,0)]:
        start,full,end=score.cue(i)
        if not start<=f<end:continue
        a=score.ease(start-1,full,f)
        b=score.ease(end-fade,end,f)
        alpha=a*(1.-b)
        for j,letter in enumerate(score.timetable[i]['字组']):
            c=score.letter(letter,w,h).point(lambda t:round(t*alpha))
            out.paste(score.paper,(round(x+j*gap+(a+b-1)*dx),round(y+(a+b-1)*dy)),c)
    return out.tobytes()
def board(tag,frames,width=960,cols=3):
    printer=Print(width)
    k=480
    tile=Image.new('RGB',(cols*k,((len(frames)+cols-1)//cols)*270))
    for j,f in enumerate(frames):
        for edition,pic in enumerate(printer.frame(f)):
            im=Image.frombytes('RGBA',printer.size,pic).convert('RGB')
            im.save(REV/(tag+('_clean' if edition else '')+f'_F{f}.png'),compress_level=2)
            if edition:continue
            reduced=im.resize((k,270),Image.Resampling.LANCZOS)
            ImageDraw.Draw(reduced).text((8,248),str(f),font=ImageFont.truetype('fonts/consola.ttf',17),fill='#ffffff',stroke_width=2,stroke_fill='#132645')
            tile.paste(reduced,(j%cols*k,j//cols*270))
    tile.save(REV/(tag+'.jpg'),quality=95,subsampling=0)
if __name__=='__main__':
    board(sys.argv[1],list(map(int,sys.argv[2:])))
