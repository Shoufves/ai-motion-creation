#version 330
uniform vec4 cut,move,folio;
uniform float f;
uniform sampler2D spire,print,foil,plate,frieze,mist;
in vec2 local;
out vec4 color;
const vec3 paper=vec3(.986,.999,1.),grey=vec3(.641,.926,1.);
const vec3 navy=vec3(.017,.061,.218),cobalt=vec3(.033,.218,.918);
const vec3 pink=vec3(.976,.125,.461),green=vec3(.044,.942,.758);
mat2 angle(float w){float v=radians(w);return mat2(cos(v),sin(v),-sin(v),cos(v));}
float S(float a,float b,float t){float q=clamp((t-a)/(b-a),0.,1.);return q*q*(3.-2.*q);}
void main(){
    vec2 q=angle(-move.z)*(local-move.xy);
    q/=move.w;
    vec4 g=texture(foil,vec2(.227*q.x-.037*cut.z,.18*q.y-.05*cut.z));
    vec4 ink=texture(foil,vec2(.112*q.y,.038*q.x+.61*q.y-.161*cut.z));
    vec2 u=vec2(.5,.5)+.152*vec2(q.x,-q.y);
    vec3 fog=texture(mist,u).rgb;
    float line=q.y-.017*q.x*q.x+.124*q.x-.037*(g.r-.5);
    float split=cut.x;
    // A paper coast and a second, thinner relief underneath its water surface.
    float x=q.x+.12*q.y;
    float y=line+.04*ink.r;
    float z=cos(.81*x+.21*cut.z);
    vec3 c=mix(cobalt,navy,S(.9,.21,fog.r));
    c=mix(c,green,S(.64,.78,fog.r+.14*g.a));
    if(folio.x>.5)c=mix(paper,grey,S(.28,.74,fog.r));
    if(folio.x>1.5)c=mix(pink,vec3(.88,.051,.411),S(.63,.28,fog.r));
    vec2 st=vec2(.497+.132*x-.061*cut.y,.598-.31*y+.21*cut.w);
    vec4 towers=texture(spire,st);
    vec4 low=texture(frieze,vec2(.49+.174*x+.048*cut.y,.691-.49*y-.19*z));
    vec4 fabric=texture(plate,u);
    vec4 city=texture(print,vec2(.58+.153*x,.49-.25*y));
    float shade=S(.12,.95,g.g+.2*ink.b);
    vec3 pall=mix(navy,cobalt,S(.16,.52,city.r));
    pall=mix(pall,green,S(.7,.94,city.r));
    if(y<.51+.84*cut.w+x*.16+.035*ink.r)c=mix(c,pall,S(.15,.7,city.r)*.64);
    if(st.x>0.&&st.x<1.&&st.y>0.&&towers.a>.37){
        vec3 face=mix(cobalt,paper,S(.21,.89,towers.r));
        face=mix(face,navy,S(.31,.16,towers.r));
        if(folio.x>1.5)face=mix(navy,paper,S(.51,.69,towers.r));
        c=face;
    }
    if(low.a>.53&&y<.67)c=mix(navy,grey,S(.37,.87,low.r+g.a*.11));
    // The leading highlight is an opening in the submerged architecture, not a drawn arrow.
    float h=split+.147*x;
    float gap=max(.01,.101+.11*sin(.87*x)+.124*cut.w);
    float mark=y-h;
    float broken=mark-.11*ink.g;
    if(mark<.0){
        c=mix(navy,cobalt,S(.42,.72,fabric.r));
        if(folio.x>1.5)c=mix(navy,cobalt,S(.36,.49,fabric.r));
        if(folio.x>.5&&folio.x<1.5)c=mix(pink,navy,S(.036,.69,fabric.r));
        if(g.a+.58*ink.g>1.09)c=mix(c,grey,.46);
        if(abs(broken)<.35+.28*ink.a)c=mix(c,green,S(.56,.84,ink.g));
    }
    if(abs(broken)<gap+.018*ink.g)c=mix(pink,green,S(-.17,.08,mark));
    if(abs(mark)<gap*.39+.017*ink.r)c=paper;
    if(abs(y-h-.34+.06*ink.r)<.018)c=pink;
    float wedge=abs(q.y+.051*x-.066)-(.064+.086*x)+.027*(ink.b-.62);
    if(x>-.77-.11*cut.y&&wedge<0.)c=paper;
    if(wedge<-.037&&x>-.56)c=navy;
    if(x>-.32&&wedge<-.067)c=green;
    color=vec4(c,1.);
}
