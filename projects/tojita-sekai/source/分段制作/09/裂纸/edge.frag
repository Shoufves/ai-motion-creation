uniform vec3 loc,bx,by,bz,last;
uniform vec2 load;
uniform sampler2D Vitreum,Nocturne,Enamel,Watershed;
float grain(float x){
    float a=floor(x);
    return mix(hash(vec2(a,2.7)),hash(vec2(a+1.,2.7)),fract(x))-.5;
}
float fibres(float h){
    return .129*grain(h*7.1)+.094*grain(h*17.2)+.051*grain(h*43.)
        +.033*grain(h*114.)+.017*grain(h*351.)+.007*grain(h*803.);
}
float cut(float d,float w){
    float a=max(.00028,.56*fwidth(d));
    return ss(w+a,w-a,abs(d));
}
uniform sampler2D Rip;
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 ray=normalize(p.x*bx+p.y*by+.91*bz);
    float v=loc.z;
    float dist=last.z-v;
    vec3 zero=voidfield(p,ray);
    if(dist<.91){pixel=vec4(zero,1.);return;}
    vec2 delta=loc.xy-last.xy;
    vec2 travel=ray.xy/ray.z;
    vec2 g=delta+travel*dist;
    vec2 gap=g*(.91/dist);
    float air=ss(75.,120.,v)-ss(138.,171.,v);
    float turn=ss(188.,239.,v)-ss(277.,355.,v);
    float dawn=ss(10721.,10728.,f);
    float approach=ss(10788.,10954.,f);
    float slant=.71-.57*air-1.21*turn+.26*approach;
    vec2 k=rot(slant)*gap;
    vec2 pos=.5+rot(.141)*g*.0031;
    vec3 n=texture(Nebula,ping(vec2(.56,.38)+.753*k+.00032*v)).rgb;
    vec3 midnight=texture(Nocturne,ping(vec2(.4,.55)+k*.61-v*.0004)).rgb;
    vec3 swirl=texture(Stratum,ping(.5+rot(.46)*k*vec2(.672,1.22)+.000571*v)).rgb;
    vec3 sky=texture(Stratum,ping(vec2(.41,.61)+rot(-.32)*g*vec2(.0015,.0036))).rgb;
    vec3 ghost=texture(Watershed,ping(.47+rot(-1.04)*g*vec2(.0024,.0043))).rgb;
    float r=length(k*vec2(.73,1.));
    vec3 bg=vec3(.009,.017,.151)+n*.365+midnight*.19;
    bg+=exp(-7.5*abs(k.x-.34*k.y-.156*k.y*k.y))*vec3(.018,.143,.373)*ss(.12,.47,r);
    bg=mix(bg,mix(china,swirl,.55),(.82*turn+.88*air)*ss(.03,.39,r+.087*lum(swirl)));
    bg=mix(bg,sky,ss(164.,219.,v)*ss(279.,251.,v)*ss(.041,.394,r)*.842);
    float weight=ss(.37,.79,lum(ghost)+.27*lum(sky));
    vec3 day=mix(mix(ghost,blue,.15),sky,.35+.57*weight);
    bg=mix(bg,day,dawn*(.84-.16*approach));
    vec2 q=g/24.;
    q.y/=1.06;q.x+=.129*q.y;
    float r0=length(q);
    float coord=atan(q.y,q.x)/(2.*PI)+.5;
    vec4 cutout=textureLod(Rip,vec2(coord,.5),0.);
    float d=r0-cutout.x;
    float aa=min(.063,max(.0005,.56*fwidth(r0)));
    float fibre=grain(coord*453.)+.68*grain(coord*1142.);
    float crumb=ss(.51,.13,abs(q.y+.27));
    float stripe=ss(.48,.93,q.x+.12*q.y);
    vec2 sample0=vec2(.442,.573)+rot(-.28)*g*vec2(.134,.212)/24.;
    sample0+=vec2(-.021,.008)*ss(10781.,10952.,f)+vec2(.009,.005)*ss(10797.,10962.,f)*sin(6.*sample0.yx+vec2(.92,.0));
    vec3 sheet=texture(Stratum,ping(sample0)).rgb;
    float bounce=ss(10764.,10849.,f);
    float back=ss(10833.,10903.,f);
    float shelf=ss(6.23,1.44,r0);
    vec3 billows=mix(bg,sheet,shelf*(.24+.74*dawn));
    float m=ss(3.4,.08,r0);
    vec3 face=mix(billows,vec3(.494,.741,.959),.177*m);
    float crease=ss(.15,.014,d)*(1.-stripe)*(.61+.21*grain(12.*coord));
    float k0=ss(10802.,10871.,f);
    float rightside=q.x+1.096-.31*sq(q.y+.28);
    float fold=ss(.79,.41,abs(q.y+.104))*(.59+.14*grain(7.07*q.y));
    float peel=fold*ss(.16,.017,abs(rightside+.13*k0+.43*back))*ss(10924.,10871.,f);
    float wind=ss(.79,.019,abs(q.y+.43+q.x*.24-.62*back));
    float turning=peel*(.33+.67*wind)+.33*crease;
    face=mix(face,vec3(.038,.11,.334),turning);
    float side=mix(.82,.23,ss(.01,.22,q.y+.86*q.x));
    float skin=(.039+.046*grain(11.*coord)+.028*grain(63.*coord))*(1.-.94*stripe);
    float seam=r0-mix(cutout.x,cutout.y,.76);
    vec3 pulp=mix(vec3(.36,.433,.648),vec3(.981,.963,.898),side+.29*fibre);
    face=mix(face,pulp,ss(skin+aa,skin-aa,seam));
    float inside=r0-cutout.y+.009+.021*stripe*fibre;
    vec3 tooth=mix(vec3(.111,.159,.252),vec3(.703,.758,.816),crumb+.2*fibre);
    vec3 c=mix(zero,tooth,ss(-aa,aa,inside));
    float hairs=ss(.39,.91,cutout.w)*ss(-.113-.124*abs(fibre),-.037,d);
    c=mix(c,pulp,hairs*ss(.109,.033,d)*ss(164.,69.,dist));
    c=mix(c,face,ss(-aa,aa,d));
    pixel=vec4(c,1.);
}
