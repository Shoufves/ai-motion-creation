"""Two lines under the actual five moving petals. No proxy frames in the master."""
from publish import *
import csv
from PIL import Image,ImageFont,ImageDraw
from fontTools.ttLib import TTFont

VERSION='Colophon'
VESP=C/'Frames'/'Vesper_B'
FIRST=12356
FONT_DIR=C/'Project'/'ColophonFonts'
STYLE=json.loads((S/'colophon.json').read_text('utf8'))
W,H=1920,1080
AA=4

def face(file,size,letters):
    path=FONT_DIR/Path(file).stem/file
    if not path.exists():
        src=next((ROOT/'local-input').rglob(file))
        path.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(src,path)
        shutil.copyfile(src.with_name('OFL.txt'),path.with_name('OFL.txt'))
    with TTFont(path) as tt:
        cm=tt.getBestCmap()
        assert all(cm.get(ord(c)) for c in letters)
    return ImageFont.truetype(str(path),round(size*AA))

def run(text,font,track,stroke):
    plane=Image.new('L',(W*AA,180*AA))
    draw=ImageDraw.Draw(plane)
    for i,c in enumerate(text):
        x=8*AA+font.getlength(text[:i+1])-font.getlength(c)+i*track*AA
        draw.text((round(x),120*AA),c,font=font,anchor='ls',fill=255,stroke_width=stroke)
    return plane.crop(plane.getbbox())

def typeset():
    sty=STYLE
    music,artist=sty['credit'].rsplit(' ',1)
    a=run(sty['title'],face(sty['latin'],sty['title_px'],sty['title']),sty['title_tracking'],0)
    b=run(music,face(sty['latin'],sty['credit_px'],music),sty['credit_tracking'],1)
    c=run(artist,face(sty['kana'],sty['kana_px'],artist),sty['kana_tracking'],2)
    gap=sty['credit_gap']*AA
    lines=[]
    for parts,name in [([a],'title'),([b,c],'credit')]:
        width=sum(d.width for d in parts)+gap*(len(parts)-1)
        assert width<W*.79*AA
        offset=(AA*W-width)//2
        canvas=Image.new('L',(W*AA,H*AA))
        for d in parts:
            canvas.paste(d,(offset,sty[name+'_y']*AA-d.height//2))
            offset+=d.width+gap
        plate=np.asarray(canvas.resize((W,H),Image.Resampling.LANCZOS))
        coords=cv2.boundingRect(np.uint8(plate>30))
        print(name,sty[name],coords,flush=True)
        lines.append((name,plate,np.uint8(sty[name+'_color'])))
    return lines

class Inlay:
    def __init__(self):
        self.lines=typeset()
        self.st=Stage(W)
        before=(S/'dawn.glsl').read_text('utf8').split('void main(){')[0]
        params={'petal':'Bloom','plates':'Veins','etch':'Crust','relief':'Cameo','rails':'LightRail'}
        self.mat=self.st.build('reveal.glsl',{k:'Art/'+v for k,v in params.items()},
                               (S/'press.glsl').read_text('utf8')+before)
        self.fade=STYLE['fade_from'],STYLE['black_from']
    def mask(self,f):
        if f>=12478:return np.ones((H,W),'f')
        p,vao,items=self.mat
        for i,tx in enumerate(items):tx.use(i)
        p['W']=float(W)
        p['f']=float(f)
        vao.render(gl.TRIANGLES,vertices=3)
        inv=np.frombuffer(self.st.fbo.read(components=1,alignment=1),np.uint8).reshape(H,W)
        # Seal subpixel joins, keep the palm of the flower opaque until its edge passes.
        inv=cv2.erode(inv,np.ones((5,5),'B')).astype('f')
        u=np.clip((inv-68.)/176.,0.,1.)
        return u*u*(3.-2.*u)
    def imprint(self,f,im,root=None):
        inv=self.mask(f)
        t0,t1=self.fade
        q=np.clip((f-t0)/(t1-t0),0.,1.)
        fade=1.-q*q*(3.-2.*q)
        stats=[]
        for key,ink,c in self.lines:
            al=np.uint8(np.rint(ink*inv*fade))
            stats.append(float(al.sum()/ink.sum()))
            if root:
                rgba=np.empty((H,W,4),'B')
                rgba[:,:,:3]=c
                rgba[:,:,3]=al
                assert cv2.imwrite(str(root/key/(str(f)+'.png')),cv2.cvtColor(rgba,cv2.COLOR_RGBA2BGRA),[cv2.IMWRITE_PNG_COMPRESSION,2])
            x,y,w,h=cv2.boundingRect(ink)
            k=al[y:y+h,x:x+w,None].astype('f')/255
            a=im[y:y+h,x:x+w]
            a[:]=np.rint((1.-k)*a+k*c).astype('B')
        return stats

def frame(f):
    base=cv2.imread(str(VESP/'Ink'/(str(f)+'.png')))
    if 12034<=f<12478:
        layer=cv2.imread(str(VESP/'Fig'/(str(f)+'.png')),-1)
        cv2.copyTo(layer[:,:,:3],layer[:,:,3],base)
    return cv2.cvtColor(base,cv2.COLOR_BGR2RGB)

def tail(a,b,root=None):
    press=Inlay()
    readings=[]
    for f in range(a,b):
        im=frame(f)
        if f>=FIRST:
            stats=press.imprint(f,im,root)
            readings.append((f,*stats))
            if f%10==0 or f in (12356,12417,12429,12505,12536):
                print(f,*np.round(stats,4),flush=True)
            if root and f in (12356,12372,12386,12401,12413,12427,12461,12505,12519,12536,12569):
                save(root/'Scope'/f'{f}.png',im)
        yield im
    key=root.name if root else 'ColophonTest'
    dest=C/'Proof'/key
    dest.mkdir(exist_ok=True)
    with (dest/'reveal.csv').open('w',encoding='utf8',newline='') as fp:
        w=csv.writer(fp)
        w.writerow(['F','title_coverage','credit_coverage'])
        w.writerows(readings)
if __name__=='__main__':
    output(12291,T,W,sys.argv[1],tail(12291,T))
