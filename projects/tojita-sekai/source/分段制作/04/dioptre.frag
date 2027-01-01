#version 330
uniform vec4 eye,flash;
uniform float f;
uniform sampler2D cloud,spray,shore,metal,foil;
in vec2 plane;
out vec4 color;
const vec3 white=vec3(.975,1.,1.),pearl=vec3(.689,.93,1.);
const vec3 blue=vec3(.021,.234,.994),indigo=vec3(.012,.064,.27);
const vec3 pink=vec3(.989,.152,.494),jade=vec3(.126,.996,.79);
mat2 spin(float k){float q=radians(k);return mat2(cos(q),sin(q),-sin(q),cos(q));}
float S(float a,float b,float x){float t=clamp((x-a)/(b-a),0.,1.);return t*t*(3.-2.*t);}
void main(){
    vec2 p=plane-eye.xy;
    vec2 g=spin(-eye.w)*p;
    vec2 q=g/eye.z;
    float t=(f-4840.)*.046;
    float x=q.x,y=q.y;
    float u=.20+.116*t;
    vec4 brush=texture(foil,vec2(x*.063-u,y*.13+.19*t));
    vec4 dab=texture(foil,vec2(.22*q.x-.63*t,.39*q.y-.11*t));
    float ridge=.26+.12*cos(x*2.71)+brush.g*.061;
    float width=1.-abs(q.x+.28);
    vec2 coords=vec2(.5,.46)+vec2(.245,-.29)*plane;
    float cloud0=texture(cloud,coords+vec2(.018*sin(t),.0)).r;
    float lace=texture(metal,coords).g;
    vec2 reach=vec2(.51+.208*plane.x+.024*sin(t),.84-.25*plane.y+.032*brush.g);
    vec4 houses=texture(shore,reach);
    float texture0=.27*dab.r+.66*brush.g+.13*brush.a;
    float rim=abs(y+.041*x)-(.014+.111*(x+.5));
    // The tracing is the polished inside of the water; its open edge is not an iris.
    float top=min(.74*x+.77,.74-.42*x-.031*x*x);
    float bottom=max(-.29-.246*x,-.78+1.12*(x-.68));
    float edge=min(top-y,y-bottom);
    float side=step(top-y,y-bottom);
    float edge2=edge+(.081*dab.r+.086*brush.b)*(1.-side);
    vec3 sky=mix(blue,pearl,S(.081,.74,cloud0));
    sky=mix(sky,white,S(.58,.93,cloud0));
    vec3 c=mix(indigo,blue,S(.29,.49,texture0));
    c=mix(c,jade,S(.46,.86,texture0)*.44);
    if(edge2<0.&&side>.5){
        c=mix(indigo,blue,.22+.44*texture0);
        if(edge>-.24)c=mix(blue,indigo,S(.22,.79,lace+.3*texture0));
        if(edge<-.25&&edge>-.28)c=jade;
    }
    if(side<.5&&edge2<.04){
        float y0=.29-.42*y-.102*x+.061*brush.g;
        vec4 marks=texture(shore,vec2(.497+.21*plane.x+.052*t,y0));
        c=mix(c,mix(indigo,jade,S(.31,.88,marks.r)),marks.a);
    }
    if(edge2>-.044)c=pink;
    if(edge2>-.018)c=white;
    if(edge2>.0){
        c=sky;
        if(edge2<.064)c=side>.5?jade:indigo;
        if(edge2<.046)c=white;
        if(y<-.09)c=mix(c,blue,.64*S(-.06,-.36,y));
        if(flash.y>.5)c=mix(indigo,pink,S(.47,.71,cloud0));
    }
    if(flash.x>.05){
        float root=flash.x;
        float echo=y-.33*x-.056*brush.g;
        float bar=abs(echo+.27-.15*root);
        if(bar<root*.105)c=mix(blue,jade,.56*texture0);
        if(abs(bar-.014)<.023)c=white;
        float next=abs(y+.17*x+.11-.218*root);
        if(next<root*.156)c=mix(indigo,blue,S(.32,.87,lace));
        if(next<root*.063)c=mix(white,pink,S(.62,.72,dab.g));
    }
    if(rim<.002&&x>-.39)c=indigo;
    if(rim<-.026&&x>-.39)c=white;
    if(rim<-.066&&x>.11)c=mix(pink,white,S(.08,.54,texture0));
    if(flash.z>.0)c=mix(c,vec3(.07,.1,.371),flash.z*.71);
    color=vec4(c,1.);
}
