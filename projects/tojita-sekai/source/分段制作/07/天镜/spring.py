"""06 tail patch, first-person tilt, title lock and breathing reflection."""
from studio import *
def characters():
    size=480
    canvas=Image.new('L',(size*3,size*2))
    pen=ImageDraw.Draw(canvas)
    for i,g in enumerate('偽の空が覆う'):
        font='NotoSerifJP-'+('Regular' if i%2 else 'Bold')+'.otf'
        face=ImageFont.truetype(str(home.parents[1]/'01/Final03/Film/fonts'/font),424)
        a,b,c,d=pen.textbbox((0,0),g,font=face)
        pen.text((size*(i%3+.5)-(a+c)/2,size*(i//3+.5)-(b+d)/2),g,255,font=face)
    return np.array(canvas)

def trace():
    p=rgba(art/'Lumen.png')
    assert p.shape[0]==p.shape[1]==1254
    ink=p[:,:,1].copy()
    # Traced outer and inner canthi. Leave the wisps crossing her temples intact.
    for path in [[(222,622),(287,608),(352,569),(440,557),(562,591),(545,644),(527,725),(363,716),(328,690),(312,662),(280,653),(223,647)],
                 [(588,892),(669,892),(669,939),(588,939)]]:
        cv.fillPoly(ink,[np.asarray(path,np.int32)],0)
        if len(path)>6:cv.fillPoly(ink,[np.asarray([(1254-x,y) for x,y in path],np.int32)],0)
    # Restore the narrow temple locks separately from the moving lid.
    for pts in [[(234,570),(246,615),(264,662),(284,706)],[(277,568),(294,636),(329,694),(368,729)]]:
        a=np.linspace(0,1,58)[:,None]
        p0,p1,p2,p3=np.array(pts)
        q=(1-a)**3*p0+3*a*(1-a)**2*p1+3*a*a*(1-a)*p2+a**3*p3
        for i in range(2):
            cv.polylines(ink,[np.int32(q*16)],False,182,1,cv.LINE_AA,4)
            q[:,0]=1254-q[:,0]
    # The original study has a long pointed jaw. Redraw the cheeks and chin as
    # contiguous cubic contours; keep the neck and shoulders on a separate plate.
    shoulder=np.zeros_like(ink)
    for side in (1,-1):
        def spline(buf,pts,value,thickness):
            t=np.linspace(0,1,96)[:,None]
            a,b,c,d=np.array(pts)
            q=(1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d
            q[:,0]=627+side*(q[:,0]-627)
            cv.polylines(buf,[np.int32(q*16)],False,value,thickness,cv.LINE_AA,4)
        spline(ink,[(333,850),(380,971),(492,1049),(627,1120)],0,25)
        spline(ink,[(328,835),(361,938),(449,996),(537,1030)],255,2)
        spline(ink,[(537,1030),(580,1049),(600,1058),(627,1058)],255,2)
        spline(shoulder,[(469,1006),(471,1123),(471,1129),(227,1188)],221,2)
        spline(shoulder,[(458,1086),(482,1126),(553,1163),(610,1165)],123,1)
        spline(shoulder,[(327,1152),(343,1159),(372,1204),(383,1253)],201,2)
    b=cv.dilate(ink,cv.getStructuringElement(cv.MORPH_ELLIPSE,(3,3)))
    return np.dstack([cv.addWeighted(ink,.84,b,.37,0),cv.GaussianBlur(ink,(0,0),3.3),shoulder])

def typesource():
    code=(here.parent/'返照/mirror.frag').read_text(encoding='utf8')
    code=code.split('// The lens pitches')[0]
    return code.replace('8015.,8016.,8018.,8027.,8040.,8052.','8012.,8012.,8017.,8026.,8040.,8052.').replace('fade*s(8014.,8016.)','fade*s(8009.,8012.)').replace('float wiggle=sin(frame*.51+float(i)*1.6)*.0014;','float wiggle=0.;')
class Opening(Plate):
    def __init__(self,w):
        super().__init__(w)
        self.src=typesource()+(here/'water.frag').read_text(encoding='utf8')
        for k in ['sun','ocean']:self.upload(k,rgb(old/'Art'/(k+'.png')))
        self.upload('palm',next(decode(prev,7945,8005,8006))[1])
        self.upload('clouds',rgba(old/'Art/clouds.png'))
        self.upload('basin',rgb(art/'AtlasQuay.png'))
        self.upload('engraved',next(decode(old/'Type/Title.mov',8064,8154,8155,fmt='rgba'))[1][:,:,3])
        self.upload('portrait',trace())
        self.upload('types',characters())
        self.titles=None
    def type(self,f):
        if self.titles is None or f!=self.tf+1:
            self.titles=decode(old/'Type/Title.mov',8064,f,8196,fmt='rgba')
        self.tf=f
        i,fg=next(self.titles)
        assert i==f
        scale=.622*self.w/1920
        # Resample in premultiplied space; convert back to straight coverage for the edit.
        fg[:,:,:3]=((fg[:,:,:3].astype('uint16')*fg[:,:,3:4]+127)//255).astype('uint8')
        dx=-31.*min(1,max(0.,(f-8136)/8))
        m=np.array([[scale,0,self.w*.5-(960-dx)*scale],[0,scale,self.h*.5-540*scale]])
        return cv.warpAffine(fg,m,(self.w,self.h),flags=cv.INTER_LINEAR)
    def shot(self,f,kind):
        self.run('nadir',self.src,frame=float(f),kind=kind)
        return self.read(4 if kind==2 else 3)
    def render(self,f,text=True):
        samples=1
        if 8011<=f<8076:samples=(10 if 8050<=f<=8071 else 4) if self.w>1280 else 3
        if 8263<f<8276:samples=10
        if samples>1:
            accum=np.zeros((self.h,self.w,3),np.uint16)
            half=.088 if f>8263 else .218
            for off in np.linspace(-half,half,samples):accum+=self.shot(f+off,1)
            a=((accum+samples//2)//samples).astype('uint8')
            if text and f<8075:a=layer(a,self.shot(f,2))
        else:a=self.shot(f,int(not text))
        if text and 8064<=f<8196:
            fg=self.type(f)
            if 8138<=f<8176:
                col=np.linspace(-1,1,self.w)
                glint=np.exp(-((col-((f-8139)*.033-.51))/.067)**2)
                for channel,c in enumerate([.51,.12,.025]):
                    fg[:,:,channel]=(fg[:,:,channel]*(1.-glint*c)).astype('uint8')
            a=cv.add(fg[:,:,:3],((a.astype('uint16')*(255-fg[:,:,3:4])+127)//255).astype('uint8'))
        return a

def stream(opening,start,end):
    if start<8005:yield from decode(prev,7945,start,min(8005,end),opening.w)
    for f in range(max(start,8005),end):yield f,opening.render(f)

if __name__=='__main__':
    mode,tag,w,*args=sys.argv[1:]
    w=int(w)
    s=Opening(w)
    if mode=='film':
        i,j=map(int,args)
        output(review/(tag+'.mp4'),w,i,j,stream(s,i,j),12,(8005,8010))
    else:
        cells=[]
        for f in map(int,args):
            a=s.render(f,mode!='plate')
            cells.append((f,a))
            if w>=1280:Image.fromarray(a).save(review/(tag+str(f)+'.png'),compress_level=2)
        board(tag,cells,488,min(3,len(cells)))
