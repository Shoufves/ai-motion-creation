#version 330
uniform float f;
uniform vec4 glass,swell,cut;
uniform sampler2D bed,sky,foil,coral,residue;
in vec2 plane;
out vec4 color;
const vec3 ash=vec3(.006,.031,.138),indigo=vec3(.038,.104,.602);
const vec3 mint=vec3(.034,.988,.782),aqua=vec3(.047,.641,.868);
const vec3 pink=vec3(.95,.077,.37),pearl=vec3(.97,1.,1.);
float S(float a,float b,float t){float x=clamp((t-a)/(b-a),0.,1.);return x*x*(3.-2.*x);}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float sq(float a){return a*a;}
void main(){
    vec2 r=plane-glass.xy;
    vec2 q=rot(radians(-glass.z))*r/glass.w;
    float t=swell.w;
    float tilt=1.+.171*q.x-.054*q.y;
    vec2 u=q/max(.27,tilt);
    vec2 g=u*.181;
    float x=u.x-swell.x;
    float flow=.16*t;
    float arc=.058*u.x*u.x+.123*sin(1.23*u.x-.26*t);
    vec4 b=texture(foil,g*vec2(.77,1.28)+vec2(-flow,.28));
    vec4 a=texture(foil,vec2(.045*u.y,.16*u.x-.3*flow)+vec2(.23,.034*b.g));
    vec4 p=texture(foil,vec2(.1*u.x-.17*t,.24*u.y+.33*b.g+.56*a.b));
    float grain=.042*(a.r-.37)+.028*(p.g-.63);
    float v=u.y-arc;
    float sg=v<0.?-1.:1.;
    float wide=swell.y*sqrt(max(0.,x))*S(-.01,.19,x);
    float lip=wide*(1.+.091*sin(x*1.9+.36*sg)+.085*(p.b-.52)+.17*(a.g-.57));
    float hold=S(-.01,.47,x);
    float distance=abs(v)-lip+grain*hold;
    vec2 ed=vec2((x+.08*t)*.109,distance*.25+.01*x);
    vec4 comb=texture(foil,ed);
    float h=distance+.089*b.g+.07*comb.r+.038*p.r;
    float shadow=S(1.66,-.028,h-.26*a.r-.4*b.b-.41*(x*.31));
    float salt=S(.41,.91,.23*p.r+.32*b.r+.24*a.g+.32*comb.g);
    vec3 under=mix(ash,indigo,shadow*.87+salt*.38);
    under=mix(under,vec3(.015,.591,.579),S(.42,.94,.35*b.b+salt*.42+.37*shadow));
    under=mix(under,aqua,salt*.39);
    float caustic=texture(residue,vec2(.51,.47)+plane*vec2(.223,-.382)+.06*(p.a-.49)).r;
    under+=vec3(.071,.19,.158)*caustic*shadow;
    vec2 world=vec2(.51+.206*plane.x-.06*sin(.72*t),.206-.166*plane.y+.035*cos(.76*t));
    vec3 heaven=texture(sky,world).rgb;
    vec4 tower=texture(coral,vec2(.511+.191*plane.x,.94-.37*abs(v)+.083*b.g));
    float slit=abs(v)-.047*wide-.017;
    float leading=S(-.4,-.036,x);
    float foam=lip+.068*a.g+grain;
    float foamEdge=distance-.069*comb.b-.074*p.g;
    float lipShadow=S(.0,.42,x);
    if(cut.x==1.){
        under=mix(indigo,ash,S(.42,.63,b.g));
        under=mix(under,mint,S(.67,.84,salt));
        heaven=mix(pink,pearl,S(.43,.96,heaven.r));
    }
    if(cut.x==2.){
        under=mix(mint,pearl,S(.32,.76,a.r*.71+.22*p.g));
        heaven=mix(ash,indigo,S(.43,.67,heaven.r));
    }
    vec3 c=under;
    float width=.083+.16*wide+.026*comb.r;
    float dynamic=distance-(.067+.041*b.r)*lipShadow;
    if(dynamic<width&&x>0.){
        c=mix(indigo,mint,S(.082,.83,comb.g*.42+b.r*.66));
        c=mix(c,pearl,S(.67,.88,salt+.37*comb.r));
        if(sg<0.&&dynamic<.2*width)c=mix(c,pink,.8);
        if(dynamic<.063*width)c=pearl;
    }
    if(distance<0.&&x>0.) {
        c=mix(heaven,pearl,.19);
        if(cut.x>1.5)c=heaven;
        if(cut.y>.0){
            vec3 ribs=mix(ash,mint,S(.23,.72,tower.r));
            c=mix(c,ribs,cut.y*tower.a*S(.063,.27,abs(v)));
        }
        float glint=atan(v,x+.001);
        float mark=abs(v+.009*a.g);
        if(mark<.004+.012*wide&&comb.g>.26)c=mix(mint,pearl,a.a);
        if(abs(distance+.091)<.012+.009*comb.g&&sg>0.)c=pink;
        if(distance>-.039)c=mix(ash,pearl,S(.22,.74,comb.g));
        if(distance<-.044&&distance>-.059)c=mint;
    }
    if(abs(distance)<.018*hold)c=pearl;
    if(x>-.265&&x<.32){
        float delta=v+.02*x-.4*sq(min(.0,x+.11));
        float w=.052*S(-.265,-.17,x)*max(.0,1.-2.*(x+.165));
        if(abs(delta)<w*1.37)c=ash;
        if(abs(delta)<w)c=x<-.116&&x>-.153?pink:pearl;
    }
    float shine=S(.122,0.,length(vec2(x+.059,v)));
    c+=vec3(.63,1.,.94)*shine*.63;
    color=vec4(c,1.);
}
