"""The far shore is the spectrum. The inner waterwall is a stepped optical instrument."""
import sys
from surface import HERE,WORK,WAVE,write,np
sys.path.insert(0,str(HERE.parent/'04/潮汐'))
import tide04 as tide
from press import ROOT,soft,out,cut
from bend04 import soundings
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d

def stft(a=4500,b=4631):
    # Absolute sample positions. Longer bass windows, fast treble; no forward smoothing.
    rate,song=wavfile.read(WAVE,mmap=True)
    assert rate==44100 and song.shape[1]==2
    audio=song[1470*a-4096:1470*b+4096]
    edges=np.geomspace(44,15500,37)
    frames=np.arange(b-a)*1470+4096
    energy=[]
    for n in [6144,2048,1280]:
        raw=audio[frames[:,None]+np.arange(-n//2,n//2)]
        p=np.abs(np.fft.rfft(raw*np.hanning(n)[None,:,None],n=8192,axis=1))**2
        bins=np.fft.rfftfreq(8192,1/44100)
        for lo,hi in zip(edges[:-1],edges[1:]):
            if n!=(6144 if hi<260 else 2048 if hi<1750 else 1280):continue
            energy.append(np.sqrt(p[:,(bins>=lo)&(bins<hi),:].mean(axis=(1,2))))
    amp=20*np.log10(1.e-6+np.array(energy).T)
    ceiling=np.percentile(amp,97,axis=0)
    signal=np.clip(1+(amp-ceiling)/22.,0.,1.)**1.58
    signal=gaussian_filter1d(signal,.51,axis=1)
    for j in range(1,len(signal)):
        signal[j]=np.maximum(signal[j],signal[j-1]*.67)
    np.savetxt(WORK/'shore36.csv',np.column_stack((np.arange(a,b),signal)),delimiter=',',
               fmt=['%d']+['%.4f']*signal.shape[1],header='frame,'+','.join('%.1fHz'%h for h in np.sqrt(edges[1:]*edges[:-1])),comments='')
    return signal

class Resonance(tide.TidePress):
    def __init__(self,w):
        super().__init__(w)
        self.fft=stft()

    def prepare(self):
        if 'sounding' in self.passes:return
        def text(n):return (ROOT/n).read_text(encoding='utf8')
        shared=text('shale.glsl')
        vert=text('shoal.vert').replace('//common',shared)
        vert=vert.replace('out vec3 W,normal;', '''out vec3 W,normal;
        uniform float octaves[36];
        uniform float unfold;
        out vec4 scaleInfo;
        ''')
        v=vert.index('    float angle=')
        end=vert.index('    vec2 ray=',v)
        vert=vert[:v]+'''    float cell=st.x*192.;
    float key=floor(cell+.001);
    float u=cell-key;
    float angular=(key+.5-96.)*.032724923;
    float angle=angular+(u-.25)*.0537;
    float note=abs(key+.5-96.);
    int i=int(mod(floor(note),70.));
    int id=i<=35?i:70-i;
    float level=octaves[id];
    float ridge=.20+.8*smoothstep(.0,11.,note);
    float rise=unfold*ridge*(.035+.965*pow(level,1.35));
    scaleInfo=vec4(u*2.,st.y,level,sign(angular));
''' +vert[end:]
        vert=vert.replace('float v=slab==1?a:.811+.066*ledge;','float v=(.684+.05*ledge)*(.16+.84*st.y);')
        start=vert.index('    if(slab==2)')
        vert=vert[:start]+'''    float boost=st.y*st.y*rise;
    height+=k*(-.37+st.y*1.3+boost*21.6);
    reach-=k*(.53+boost*5.2+1.47*st.y);
''' +vert[vert.index('    vec2 xy=ray'):]
        frag=(HERE/'ranks.frag').read_text(encoding='utf8').replace('//common',shared)
        self.passes['sounding']=self.c.program(vertex_shader=vert,fragment_shader=frag)
        base=text('shale.frag').replace('//common',shared+'\n#define main paintWater')
        vs=text('shoal.vert').replace('//common',shared+'\nuniform float octaves[36];\nuniform float unfold;')
        vs=vs.replace('    vec2 xy=ray', '''    float bin=mod(abs(angle)*30.55775,70.);
    float band=bin<=35.?bin:70.-bin;
    int i=int(band);
    float pressure2=mix(octaves[i],octaves[min(35,i+1)],fract(band));
    height+=v*v*k*unfold*(pressure2-.36)*6.4;
    vec2 xy=ray''')
        self.passes['shoal']=self.c.program(vertex_shader=vs,fragment_shader=base+'\n#undef main\n'+text('shoal.frag'))

    def shoal(self,u,tex):
        self.prepare()
        f=self.frame
        wave=soundings(f)
        params=dict(u,**wave,octaves=self.fft[f-4500].tolist(),
                    unfold=(.54+.46*soft(f,4517,4522))*(1.-soft(f,4612,4627)))
        self.sheet(True)
        for layer in (1,2):
            self.custom('shoal',672,98 if layer==1 else 52,dict(params,slab=layer),
                        **tex,masonry='Depth',rim='plinth',quay='citadel')
        if f<4626:
            self.custom('sounding',384,38,dict(params,slab=3),'columns',**tex)
        self.sheet()
    def rgb(self,f):
        self.frame=f
        tide.route(self,f)
        return self.finish()
if __name__=='__main__':write(Resonance)
