#version 330
uniform sampler2D face,back,litho,petal,city,feathers,stone,tide;
uniform float f;
uniform int page;
uniform vec4 cue;
in vec2 screen;
out vec4 color;
const float PI=3.141592654;
const vec3 paper=vec3(.995,.995,.971), pale=vec3(.77,.93,1.);
const vec3 blue=vec3(.03,.19,.86), deep=vec3(.002,.021,.17);
const vec3 mint=vec3(.022,.91,.764), rose=vec3(.99,.025,.319);
float s(float a,float b,float x){
    float v=clamp((x-a)/(b-a),.0,1.);
    return v*v*(3.-2.*v);
}
float line(float d,float w){
    float aa=clamp(fwidth(d)*.72,.001,.009);
    return s(w+aa,w-aa,abs(d));
}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec2 st(vec2 p){return vec2(.5)+p*vec2(.28125,.5);}
float grid(vec2 p,float scale){
    vec2 q=fract(rot(.47)*p*scale)-.5;
    return s(.31,.19,length(q));
}
float sun(vec2 p){
    return pow(sqrt(abs(p.x))+sqrt(abs(p.y)),2.);
}
vec3 print(vec3 c,vec3 high,vec3 low){
    float l=dot(c,vec3(.22,.66,.12));
    return mix(mix(deep,low,s(.03,.37,l)),mix(high,paper,s(.7,.98,l)),s(.36,.61,l));
}
// Only moving type in the impression: a second plate bites into the first one.
float press(float n){
    return cue.x<n?0.:cue.x>n?1.:1.-.31*exp(-2.8*cue.y);
}
vec3 mark(vec3 c,float x,vec3 col){return mix(c,col,clamp(x,0.,1.));}
vec3 first(vec2 p){return texture(face,st(p)).rgb;}
// The reverse is an engraved detail of the next image. The full spatial frame
// is reserved for the kick: even the last uncovered paper still has an edge.
vec3 last(vec2 p){
    vec2 pivot=page==0?vec2(-.27,.20):page==1?vec2(-.03,.25):vec2(.158,-.082);
    float k=page==0?.764:page==1?.91:.829;
    float a=page==0?-.011:page==1?.022:-.093;
    // Keep a hairline of underprint until the beat; register the star and
    // its rays to the spatial view, so the kick does not reset their scale.
    float seat=s(page==0?5.:4.,1.,cue.w);
    k=mix(k,page==0?.906:page==1?.955:.947,seat);
    a*=1.-.94*seat;
    vec2 uv=pivot+rot(a)*(p-pivot)*k;
    vec3 col=texture(back,st(uv)).rgb;
    float dots=grid(p,81.)*s(.58,.84,col.b)*s(.94,.63,col.r);
    return mix(col,mix(pale,blue,step(.46,col.g)),.23*dots);
}

vec3 atlas(vec2 p,vec3 base,vec3 foil){
    vec2 o=vec2(.0,.122);
    vec2 q=p-o;
    float r=length(q);
    float a=atan(q.y,q.x);
    vec3 dye=q.x<.0?mint:rose;
    vec3 c=base;
    vec2 u=rot(-.37)*q;
    float x=u.x;
    float y=u.y+.08*sin(3.1*u.x);
    float left=press(1.);
    float right=press(2.);
    float twin=x<.0?left:right;
    float leaf=press(3.);
    float arm=press(4.);
    float star=press(5.);
    float stamp=press(6.);
    // An engraved arc of the horizon comes back behind the eclipse.
    vec2 az=rot(-.46)*q;
    float curve=az.y-.46+.16*az.x*az.x;
    vec2 town=vec2(.49+.43*sin(1.78*az.x+.29),.83-1.45*curve);
    vec4 roof=texture(city,town);
    float atlasArea=s(.53,.55,r)*s(-.012,.0,curve)*s(.57,.29,curve);
    vec3 inkcity=print(roof.rgb,blue,deep);
    c=mark(c,atlasArea*roof.a*twin,inkcity);
    c=mark(c,line(curve,.012)*s(.51,.57,r)*twin,deep);
    c=mark(c,line(curve+.038,.0035)*s(.53,.57,r)*twin,dye);
    // The orbit above is a shadow of the one imprinted below.
    for(int i=0;i<3;i++){
        float j=float(i);
        vec2 ell=rot(-.39-.18*j)*q;
        float h=.34+j*.164;
        float ar=length(ell*vec2(.5,1./h))-.94-.12*j;
        float struck=i==0?twin:i==1?leaf:arm;
        float occ=s(.55,.59,r);
        float ks=sin((26.+j*12.)*atan(ell.y/h,ell.x*.5));
        vec3 lamp=i==0?blue:i==1?dye:deep;
        c=mark(c,occ*line(ar,i==0?.021:.008)*struck,lamp);
        c=mark(c,occ*line(ar-.065,.007)*struck*s(-.05,.12,ks),deep);
        if(i==1)c=mark(c,occ*line(ar+.058,.025)*struck,grid(p,82.)>.45?blue:pale);
    }
    // Negative plates of the same moon, differing phases on its two sides.
    for(int i=0;i<6;i++){
        float j=floor(float(i)*.5);
        float hand=mod(float(i),2.)<.5?-1.:1.;
        float rad=.359-.073*j;
        float rise=hand>0.?right:left;
        float show=j<.5?rise:j<1.5?leaf:arm;
        float cx=hand*(.83+.519*j-.045*j*j+.21*(1.-show));
        float cy=-.159*cos(j*2.18)+.08*hand+.06*j;
        vec2 v=(vec2(x,y)-vec2(cx,cy))/rad;
        float m=length(v);
        if(m>1.24||show==0.)continue;
        float terminator=length(v+vec2(hand*(.485+.16*j),-.04));
        float edge=m+.061*(foil.r-.51);
        float dark=s(.94,.97,terminator);
        vec3 acid=hand>0.?rose:mint;
        vec2 stoneUV=vec2(.46,.47)+rot(hand*.6+j*2.)*v*.42;
        vec3 shade=print(texture(stone,stoneUV).rgb,blue,deep);
        vec3 flora=texture(feathers,vec2(.5)+v*.478).rgb;
        shade=mix(shade,print(flora,acid,blue),.81*s(.18,.7,j));
        float arc=length(v+vec2(hand*.37,-.18));
        shade=mark(shade,line(arc-.58,.029),paper);
        shade=mark(shade,line(arc-.46,.008),acid);
        vec3 sky=mix(paper,mix(pale,acid,.64),grid(p,72.)*s(.34,.03,v.y));
        vec3 moon=mix(shade,sky,dark);
        vec3 opus=first(o+v*.515);
        moon=mix(moon,print(opus,acid,deep),.92*step(1.5,j));
        float g=s(.61,.558,r);
        c=mark(c,show*s(1.095,1.082,edge)*(1.-g),paper);
        c=mark(c,show*s(1.042,1.021,edge)*(1.-g),acid);
        c=mark(c,show*s(1.,.984,edge)*(1.-g),moon);
        c=mark(c,show*line(m-1.159,.013)*(1.-g),blue);
        float signet=sun(v-vec2(.29*hand,.18));
        c=mark(c,show*s(.22,.17,signet)*(1.-g),paper);
    }
    float across=x+.19*y;
    float path=y+.37-.104*across*across;
    c=mark(c,line(path,.023)*arm,paper);
    c=mark(c,line(path-.023,.007)*arm,deep);
    c=mark(c,line(path-.011,.008)*arm,rose);
    // When the sharp synth turns, the transit becomes a four-point punch.
    float n=sin(14.*a+foil.r)*.5+.5;
    float glint=abs(x+.94-mod(.066*cue.z,2.45));
    c=mark(c,s(.086,.0,glint)*s(.047,.0,abs(path))*arm,paper);
    float scale=.09+.061*leaf+.074*arm+.21*star;
    vec2 v=rot(-.12)*q;
    float sig=sun(v*vec2(.85,1.));
    c=mark(c,s(scale+.05,scale+.032,sig)*leaf,blue);
    c=mark(c,s(scale+.02,scale+.005,sig)*leaf,paper);
    float lunar=s(6084.,6094.,f);
    vec2 mote=vec2(cos(-2.05+1.16*lunar),sin(-2.05+1.16*lunar));
    vec2 stonePos=u-mote*vec2(2.12,.547);
    c=mark(c,s(.043,.032,length(stonePos))*leaf,blue);
    c=mark(c,s(.026,.021,length(stonePos))*leaf,paper);
    float corona=line(r-.543,.005)*s(-.18,.09,n-.36);
    c=mark(c,corona*arm,mint);
    // The orbital engraving unspools. Its underside is the next crystalline field.
    float reach;
    if(f>=6100.){
        reach=.112+.047*min(f-6100.,3.)+.151*pow(max(.0,f-6102.),1.56);
        float sweep=path-.31*s(.06,1.32,reach);
        float tear=abs(sweep)-reach+.024*(foil.r-.46);
        c=mark(c,s(.083,.077,tear),rose);
        c=mark(c,s(.053,.049,tear),paper);
        c=mark(c,s(.029,.015,tear),deep);
        c=mark(c,s(.0,-.008,tear),last(p));
        c=mark(c,line(tear-.109,.007),blue);
        c=mark(c,line(tear-.139,.014),mint);
    }
    return c;
}

vec3 bloom(vec2 p,vec3 base,vec3 foil){
    vec2 q=rot(-.041)*(p-vec2(.197,.186));
    vec2 v=q*vec2(1.34,.89);
    float aperture=sun(v);
    float r=length(v);
    float a=atan(v.y,v.x);
    float quadrant=mod(floor(a*2./PI)+4.,4.);
    float blade=fract(a*2./PI);
    float lobe=sin(PI*blade);
    float snap=press(1.), lift=press(2.), open=press(3.);
    float turn=press(4.), blade2=press(5.), thrust=press(6.), lift2=press(7.);
    float side=mod(quadrant,2.);
    vec3 dye=side<1.?rose:mint;
    vec3 c=base;
    // A four-leaved, bevelled window. Only the leaf impressions fill in.
    for(int i=0;i<3;i++){
        float j=float(i);
        float struck=i==0?snap:i==1?lift:turn;
        float reach=.398+.103*j+.018*side;
        float len=2.11-.33*j+.22*sin(PI*2.*blade);
        float delta=blade-.51+.24*(j-1.)+.107*sin(2.06*r);
        float factor=s(reach,len,r);
        float span=(.163+.015*j)*pow(max(.0,sin(PI*factor)),.63);
        float taper=abs(delta)-span;
        vec2 uv=vec2(.49+.447*delta/max(.001,span),.94-.89*factor);
        vec4 pet=texture(petal,uv);
        float ok=struck*s(reach,reach+.023,r)*s(len,len-.05,r);
        if(i==0)ok*=s(.27+.31*(f-6145.),.14+.31*(f-6145.),r);
        float mask=s(.003,-.004,taper);
        vec3 print0=print(pet.rgb,i==1?dye:pale,i==0?blue:deep);
        float keep=mix(1.,grid(p,83.),.13*float(i));
        c=mark(c,ok*mask*keep,mix(deep,print0,pet.a));
        float quill=(delta-.027*sin(3.7*r))+.002*sin(32.*r);
        float serrate=abs(quill)*3.-factor*2.;
        float vein=abs(fract(serrate*7.)-.5);
        c=mark(c,ok*mask*.76*line(quill,.013),dye);
        c=mark(c,ok*mask*line(quill,.004),paper);
        c=mark(c,ok*mask*s(.067,.019,vein)*s(.04,.12,abs(quill)),paper);
        c=mark(c,ok*line(taper,.003),paper);
        c=mark(c,ok*line(taper-.011,.0018),i==0?dye:deep);
    }
    float outer=aperture-1.42-.128*lobe;
    c=mark(c,line(outer,.009)*snap,blue);
    c=mark(c,line(outer-.092,.019)*lift,dye);
    c=mark(c,line(outer-.15,.004)*turn,deep);
    // A band of emblems fans out on either side, keeping the centre clear.
    float dx=abs(q.x),signx=sign(q.x);
    float z=1.02*dx+.15*q.y;
    float rid=q.y-.26*sin(3.1*z+.11)-.16*signx;
    float phase=fract(z*6.4);
    float w=.026+.13*z;
    float slope=rid+.006*sin(92.*z);
    float etch=s(.4,.65,dx)*s(w+.004,w-.003,abs(slope));
    vec3 band=mod(floor(6.4*z),2.)==0.?paper:deep;
    c=mark(c,etch*blade2,band);
    c=mark(c,line(abs(rid)-w,.006)*s(.4,.68,dx)*blade2,dye);
    float tiny=sun(vec2((phase-.5)*2.4,rid/w));
    c=mark(c,etch*blade2*s(.83,.74,tiny),mix(blue,dye,side));
    // Delay the secondary scales as the upper harmonic bends over the lower one.
    float echo=rid+.37+signx*.23*cos(2.37*dx);
    float fold=sin(18.*dx+.061*cue.z);
    float spines=s(.45,.65,dx)*turn;
    c=mark(c,spines*line(echo,.065+.032*fold),deep);
    c=mark(c,spines*line(echo,.049+.032*fold),paper);
    c=mark(c,spines*line(echo,.033+.031*fold),signx>.0?mint:rose);
    c=mark(c,spines*line(echo+.129,.004),blue);
    float bore=.66*open+.192*turn+.21*blade2+.86*thrust+(1.15+.51*max(.0,f-6173.))*lift2;
    float rim=aperture-bore+.057*(foil.b-.4);
    c=mark(c,s(.12,.08,rim)*open,rose);
    c=mark(c,s(.079,.071,rim)*open,paper);
    c=mark(c,s(.055,.038,rim)*open,mint);
    c=mark(c,s(.005,-.006,rim)*open,last(p));
    return c;
}

vec3 ribbons(vec2 p,vec3 base,vec3 foil){
    vec2 q=p-vec2(-.104,.199);
    vec2 axis=rot(-.182)*q;
    float shear=axis.x+.27*axis.y;
    float col=floor(shear/.394+.5);
    float stripe=fract(shear/.394+.5);
    float signx=sign(col);
    float column=abs(col);
    float grow=press(1.), second=press(2.), third=press(3.);
    float lift=press(4.), hop=press(5.), pull=press(6.), lift2=press(7.), stamp=press(8.);
    float deck=column<1.5?grow:column<2.5?second:third;
    float phase=mod(column+step(0.,col),3.);
    vec3 accent=signx<.0?rose:mint;
    vec3 c=base;
    float mark0=column>.5?deck:0.;
    // Vertical impressions are the same stellar arm sliced into folding pages.
    float side=mod(column,2.)==0.?1.:-1.;
    float v=axis.y*side+.32*col+.13*hop;
    vec2 frag=vec2((stripe-.5)*1.32,.52*v);
    frag+=vec2(.126*v,.42*col);
    vec3 cut=last(frag*vec2(signx,1.));
    vec3 dip=texture(feathers,.5+vec2(.42*(stripe-.5),.48*sin(3.4*v))).rgb;
    cut=mix(cut,1.-dip,.78*step(1.49,column));
    float edge=abs(stripe-.5);
    float shadow=s(.41,.395,edge);
    vec3 shade=phase==0.?print(cut,blue,deep):phase==1.?print(1.-cut,accent,deep):print(cut,pale,blue);
    float oct=fract(v*1.75+.010*foil.r);
    float bar=sun(vec2(.95*(stripe-.5),oct-.5));
    c=mark(c,shadow*mark0,shade);
    c=mark(c,line(edge-.432,.01)*mark0,accent);
    c=mark(c,s(.32,.25,bar)*mark0*lift,phase==2.?blue:paper);
    c=mark(c,s(.21,.17,bar)*mark0*lift,phase==1.?deep:accent);
    float b=shear;
    float l=axis.y-.114*b*b+.31*sin(2.2*b)-.32;
    float valley=abs(l);
    float rad=.115+.037*abs(b);
    vec4 coast=texture(tide,vec2(.5+.23*b,.34+.231*(l/rad+.07)));
    vec3 splash=print(coast.rgb,accent,blue);
    splash=mix(mix(blue,accent,s(-.82,.74,l/rad)),splash,coast.a);
    splash=mark(splash,line(abs(l/rad)-.67,.024),paper);
    float available=s(.24,.49,abs(b));
    c=mark(c,hop*available*s(rad+.035,rad+.022,valley),deep);
    c=mark(c,hop*available*s(rad+.022,rad+.013,valley),paper);
    c=mark(c,hop*available*s(rad+.01,rad,valley),splash);
    c=mark(c,hop*available*line(l+rad+.068,.006),rose);
    // A slice of the next shot is already visible through the same star.
    float sig=sun(vec2(.65*shear,.83*axis.y));
    float span=.275+.047*grow+.08*third+.098*hop+.06*pull;
    float rim=sig-span;
    c=mark(c,s(.298,.29,rim),paper);
    c=mark(c,s(.243,.235,rim),deep);
    c=mark(c,s(.158,.148,rim),pull>.0?mint:blue);
    c=mark(c,s(.09,.084,rim),paper);
    c=mark(c,s(.042,.028,rim),last(p));
    c=mark(c,line(rim+.132,.004)*(1.-stamp),deep);
    // One hinge per staff, each taking a separate impression of the sky behind it.
    float turn=column<1.?stamp:column<1.75?lift2:pull;
    float cutline=abs(stripe-.49)-.49*turn;
    float tear=s(.016,-.004,cutline)*step(.01,turn);
    float behind=turn>.01?s(-.027,.09,rim):.0;
    c=mark(c,tear*behind,last(p));
    c=mark(c,line(cutline-.006,.013)*step(.01,turn)*behind*(1.-stamp),accent);
    float swing=s(.26,.07,rim-.022)*s(-.18,.044,rim)*s(.0,.13,abs(shear));
    float spark=abs(shear+1.13-.067*cue.z);
    c=mark(c,swing*s(.091,.0,spark),paper);
    float fan=s(6243.7,6247.,f);
    float opened=1.-s(.68*(1.-fan)+.004,.71*(1.-fan)+.004,abs(shear));
    if(f>=6244.){
        c=mark(c,1.-opened,last(p));
        c=mark(c,line(abs(shear)-.69*(1.-fan),.018),paper);
        c=mark(c,line(abs(shear)-.69*(1.-fan)-.014,.005),accent);
    }
    return c;
}

void main(){
    vec3 a=first(screen);
    vec3 ink=texture(litho,screen*vec2(.77,1.27)).rgb;
    if(page==0)a=atlas(screen,a,ink);
    if(page==1)a=bloom(screen,a,ink);
    if(page==2)a=ribbons(screen,a,ink);
    float wet=abs(screen.x+.37*screen.y+1.99-.126*cue.z);
    float crystal=s(.078,.026,wet)*s(.19,.02,a.g)*grid(screen,53.);
    color=vec4(a+crystal*vec3(.08,.32,.37)+.013*(ink.g-.45),1.);
}
