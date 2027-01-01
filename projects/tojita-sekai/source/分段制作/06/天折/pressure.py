"""The upper and lower halves of the sky accumulate the strokes of the drum."""
from math import exp
from pathlib import Path
from reverse06 import Reverse, V, cv, cut, soft, out, roll, cast
from upwell05 import hits

HERE=Path(__file__).resolve().parent
PLUCK=(7164,7173,7186,7190,7199,7208,7217,7221)
WOODS=(7243,7256,7261,7269,7276,7283,7300,7305,7313,7326,7331,7340)
SNARE=(7375,7377,7379,7384,7388,7392,7401,7410,7412,7416,7421,7423)
BASS=(7427,7429,7432,7436)

def pulse(f,times,d):
    return max((exp(-(f-i)/d) for i in times if f>=i),default=0.)

def pull(f,i,d,p=2.55):
    return out(f,i-.68,i+d,p)

class Arc(Reverse):
    def render(self,f):
        if f<7160:return super().render(f)
        if f>=7440:raise ValueError(f)
        self.frame=f
        self.start('030833')
        if f<7230:
            a=pull(f,7160,16,3.24)
            b=soft(f,7163,7229)
            h=hits(f,PLUCK,3.8,2.57)/len(PLUCK)
            pos=(-.934+.242*a+.268*b,.279-.198*a+.067*b)
            twist=.222+.119*a-.23*b
            gap=.54+.39*a-.206*b
            u=dict(motion=(a,b,h,cut(f,7160,7230)),focus=(*pos,gap,twist))
            cast(self,'inturn',u,engraved='gallery',cap='citadel',fine='pipes',dust='crest',face='Hull')
        else:
            self.load(f)
        im=self.finish()
        return im if self.dims==self.size else cv.resize(im,self.size,interpolation=cv.INTER_AREA)

    def load(self,f):
        rim=pull(f,7230,22,2.85)
        t=cut(f,7230,7370)
        wl=hits(f,WOODS[::2],3.9,3.)
        wr=hits(f,WOODS[1::2],4.1,3.)
        step=(wl+wr)/len(WOODS)
        wood=pulse(f,WOODS,3.1)
        roll_up=roll(f,7342,7370,2.6)
        cinch=pull(f,7370,7,3.51)
        kick=pull(f,7397,7,3.45)
        charge=hits(f,SNARE,2.45,2.32)/len(SNARE)
        tap=pulse(f,SNARE,1.53)
        first=soft(f,7370,7397)
        gather=soft(f,7397,7423)
        strike=soft(f,7422.44,7426.12)
        low=pull(f,7427,3.5,3.1)
        end=roll(f,7427,7440,1.68)
        tone=hits(f,BASS,2.12,2.58)*.25
        bass=pulse(f,BASS,1.46)
        # Hold the optical axis still at both blows; displacement happens on the skin.
        x=-.421+.161*rim+.132*t+.128*soft(f,7340,7370)
        y=.158+.062*rim-.068*t-.052*soft(f,7344,7370)
        lean=.134+.086*rim-.13*t-.079*cinch-.011*kick
        depth=.12*rim+.164*t+.335*step+.048*(wl-wr)+.098*roll_up
        depth+=.135*cinch+.205*charge+.158*kick+.115*end
        gap=.64-.096*rim-.068*t-.185*step-.018*wood+.086*roll_up
        gap-=.146*cinch+.123*charge+.086*kick+.076*strike
        gap+=.102*low-.108*end
        gap-=.012*tap
        veil=.087*rim+.161*t+.092*step+.109*roll_up+.158*cinch
        veil+=.053*first+.149*kick+.137*gather+.146*strike
        u=dict(motion=(depth,veil,cinch,kick),focus=(x,y,max(.009,gap),lean),
               breath=(rim,t,step,soft(f,7423,7440)))
        cast(self,'crease',u,engraved='gallery',cap='citadel',inner='Chasm',dust='crest',face='Hull',farwall='Valley')
        if f<7243:return
        self.pull()
        if 'pressure' not in self.passes:
            shader=(HERE/'pressure.frag').read_text('utf8')
            for key,path in [('sky05',V.parent/'sky05.glsl'),('paper',V/'paper.glsl')]:
                shader=shader.replace('//'+key,path.read_text('utf8'))
            self.passes['pressure']=self.c.program(vertex_shader=(V.parent/'plane05.vert').read_text('utf8'),
                                                   fragment_shader=shader)
        cast(self,'pressure',dict(u,bell=(wood,wl,wr,roll_up),notes=(charge,tap,first,gather),
                release=(strike,low,end,tone),hit=(pulse(f,(7370,7397),3.16),bass,pulse(f,(7423,),2.2),0.)),
                plate='proof',tower='citadel',blueprint='gallery',blade='Hull')
