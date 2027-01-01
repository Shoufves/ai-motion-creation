#version 330
//sky05
//paper
in vec2 screen;
out vec4 color;
uniform sampler2D plate,tower,blueprint,blade;
uniform vec4 motion,focus,breath,bell,notes,release,hit;

vec3 overprint(vec3 c,vec2 p,float a,float mark,float gap){
    float rim=breath.x, t=breath.y, cinch=motion.z, kick=motion.w;
    float signedSide=sign(a);
    float turn=step(0.,a);
    float n=mix(bell.z,bell.y,turn);
    float partner=mix(bell.y,bell.z,turn);
    float reach=1.78+.32*rim-.36*t-.225*cinch-.276*kick-.319*breath.w;
    float span=p.x/reach;
    float cut=gap*(1.-sq(span))*(1.+.084*span*signedSide)*mix(.62+.35*cinch,1.,turn);
    float d=abs(a)-max(.0,cut);
    float e=ss(.0,.52,n);
    float travel=n+notes.x*8.43+cinch*2.6+kick*3.5;
    float s=p.x*signedSide;
    // The white inlay and its offset colour separate as the sky comes under load.
    float cutaway=ss(-.002,.002,d)*ss(1.26,.94,abs(span));
    float mask=ss(-.58,.04,s-.62+.263*n)*ss(1.31,1.04,s);
    float arm=.031+.016*bell.x+.009*(n-partner)+.009*sin(s*2.9+.43*n);
    float red=ss(.008,.002,abs(d-arm))*cutaway*mask;
    vec3 vermilion=mix(vec3(1.,.53,.684),vec3(.96,.178,.353),ss(.1,.9,cinch+bell.w));
    c=mix(c,vermilion,red*.78*(1.-kick));
    float bolt=s+.85-.322*n;
    float aureole=exp(-sq(bolt/.52)-abs(d)*17.);
    c+=vec3(.23,.357,.46)*bell.x*aureole*e;
    // A second return of the city, reflected and engraved into the back of the lid.
    float phase=ss(.0,.89,n);
    float flex=.09*turn+.21*cinch+.039*hit.x;
    float top=1.01+.122*sq(s+.62)-.084*n-.027*partner-.045*bell.x-.131*bell.w;
    top=mix(top,.017+.043*sq(s-.16+notes.x*.21)-.012*notes.y,cinch);
    float dist=d-top;
    float u=.51+.16*turn+.84*s-.047*travel;
    vec2 atlas=vec2(.021+.954*abs(fract(u*.5)*2.-1.),.803-dist/(.46+flex));
    vec4 print1=texture(tower,clamp(atlas,.001,.997));
    float chinaMask=ss(-.02,.0,dist)*ss(.95,.86,atlas.y)*ss(.01,.05,atlas.y)*print1.a;
    float density=ss(.012,.024,d)*ss(1.57,1.15,abs(span));
    vec3 towers=lith(print1.g+.06*mark,ink,Prussian,dusk,ice);
    towers=mix(towers,mix(Prussian,leaf,.43+print1.r*.54),.39*kick);
    c=mix(c,towers,chinaMask*density*phase*(.29+.66*cinch-.26*kick));
    float sill=ss(.005,.001,abs(dist-.017))*ss(1.32,.97,abs(span));
    c=mix(c,mix(pale,ice,turn),sill*cinch);
    // Long blade passes in front of the smaller ranks. Keep the central star clear.
    float width=.041+.049*cinch+.043*kick+.034*hit.x;
    for(int j=2;j>=0;--j){
        float k=float(j);
        float progress=travel*.094+k*.18;
        float dx=s-.186+.38*k+.32*notes.x-.16*turn;
        float shoulder=.089+.138*sq(dx)+.146*k+.084*sin(dx*2.1+.84*k);
        float stroke=d-shoulder-.055*sq(s-.4)-.53*(1.-cinch)
                        -.52*(1.-ss(.025,.23,notes.x-.23*k))+.031*notes.y+.22*notes.x;
        float m=width*(1.+.572*dx*dx);
        float st=stroke/m;
        float ltd=ss(-.05,.025,st)*ss(1.02,.98,st);
        float lip=ss(.006,.001,abs(stroke));
        float key=ss(.006,.002,abs(stroke-.84*m));
        vec2 line=vec2(.49+.274*atan(dx*1.49-.41+.923*progress),.2+.53*st);
        vec3 mat=texture(blueprint,clamp(line,.01,.99)).rgb;
        vec3 metal=lith(.86*mat.g+.13*mark,ink,blue,dusk,milk);
        vec3 ceramic=mix(metal,lightroom(line),ss(.71,.94,st)*.944);
        if(j==1)ceramic=mix(ceramic,mix(ink,vermilion,.28+.72*mat.g),.77);
        float contour=ss(.01,.068,d);
        c=mix(c,ceramic,ltd*contour*cinch);
        c=mix(c,milk,(lip+.86*key)*contour*cinch);
    }
    return c;
}
void main(){
    vec2 uv=screen*vec2(.28125,.5)+.5;
    vec3 src=texture(plate,uv).rgb;
    float rim=breath.x, t=breath.y, cinch=motion.z, kick=motion.w;
    float strike=release.x, bass=release.y, end=release.z, tone=release.w;
    vec2 p=rot(-focus.w)*(screen-focus.xy);
    float arch=p.y+(.084+.102*rim-.082*t-.075*cinch-.018*kick-.009*breath.w)*sq(p.x);
    vec2 seed=p*vec2(.29,.48)+.51;
    float mark=texture(paint,seed*1.89).r;
    float shut=max(.032,1.-strike);
    vec2 crush=vec2(p.x*(1.+.49*strike),p.y/shut);
    float stamp=ss(.997,.94,strike);
    vec3 c=src;
    if(stamp>.001){
        vec3 press=overprint(src,crush,arch/shut,mark,focus.z);
        c=mix(src,press,stamp);
    }
    // The last pressure front opens a lithographic crescent, then flattens into the type.
    vec2 q=rot(.29+.18*kick-.29*strike)*crush;
    float r=.319+.541*kick+.175*hit.x-.531*notes.w;
    float k=length(q/vec2(r*1.386,r*(.57-.26*notes.w)));
    float glint=ss(.011,.002,abs(k-1.));
    float lid=ss(1.022,1.012,k)*ss(.889,.902,k);
    vec2 stripe=vec2(.55+.26*atan(q.x,q.y)*.66,.17+5.8*(k-.87));
    float pattern=texture(blade,clamp(stripe,.002,.997)).g;
    vec3 glaze=mix(blue,ice,ss(.03,.81,pattern));
    glaze=mix(glaze,mix(rose,ice,pattern),ss(.17,.42,-q.x+.26*q.y));
    c=mix(c,glaze,kick*stamp*lid*ss(.1,.55,abs(q.x)*1.36));
    c=mix(c,pale,kick*stamp*glint);
    c+=vec3(.32,.61,.86)*exp(-abs(arch)*92.-.71*abs(p.x))*hit.z;
    float luminous=hit.x*.55+notes.y*.24+hit.z*.32+hit.y*.14;
    c+=vec3(.09,.32,.47)*luminous*exp(-abs(arch)*9.-abs(p.x)*.88);
    vec2 wave=vec2(p.x,p.y*(1.08+1.74*end));
    float radius=.028+.36*bass+.69*tone-.921*end+.055*hit.y;
    float m=length(wave);
    float face=(wave.x-wave.y*.69)/max(.001,m);
    float bladeWidth=.009+.053*sq(face-.11);
    float edge=(m-radius)/bladeWidth;
    float ring=ss(-1.08,-.91,edge)*ss(.04,-.045,edge);
    vec3 halo=mix(vec3(.032,.187,.583),ice,ss(-.74,.0,edge));
    halo=mix(halo,mix(rose,ice,.26+.28*pattern),ss(.42,.84,face));
    halo=mix(halo,milk,ss(.12,.04,abs(edge+.76)));
    c=mix(c,halo,ring*bass*(1.-ss(.37,1.,end)));
    float sweep=exp(-abs(m-radius)*22.)*bass*(1.-end);
    c+=vec3(.18,.28,.52)*ss(.004,.001,abs(m-1.26*radius))*bass*(1.-end);
    c+=vec3(.13,.24,.35)*exp(-abs(p.y)*29.-abs(p.x)*2.)*hit.y;
    c+=vec3(.089,.252,.42)*sweep;
    float big=.062+.074*hit.x+.033*notes.y+.053*strike+.057*hit.y+.078*end;
    if(f>=7370.)c=core(p,c,big,0.,.25);
    color=vec4(c,1.);
}
