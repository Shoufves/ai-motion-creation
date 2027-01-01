#version 330
uniform float f;
uniform vec4 eye,flash;
uniform sampler2D cloud,shore,metal,foil;
in vec2 plane;
out vec4 color;
const vec3 white=vec3(.973,1.,1.),pearl=vec3(.687,.925,1.);
const vec3 night=vec3(.018,.041,.205),ink=vec3(.012,.101,.559),blue=vec3(.022,.313,.972);
const vec3 mint=vec3(.155,1.,.82),rose=vec3(.994,.157,.488);
float span(float a,float b,float x){return smoothstep(0.,1.,(x-a)/(b-a));}
void main(){
    float t=f-4838.;
    float a=radians(eye.w);
    vec2 q=mat2(cos(a),-sin(a),sin(a),cos(a))*(plane-eye.xy)/eye.z;
    float x=q.x,y=q.y+.091*x-.19*x*x;
    float elapsed=.019*t+.07*flash.y;
    vec4 wash=texture(foil,vec2(.28*x-elapsed*.31,.42*y+.09*elapsed));
    vec4 inkjet=texture(foil,vec2(.19*x-elapsed,.78*y+.123*wash.b));
    vec4 frost=texture(foil,vec2(.97*x-.73*elapsed,1.83*y+.23*inkjet.a));
    float speck=.46*wash.b+.35*frost.g+.37*inkjet.r;
    float rise=.24+.26*flash.w+.095*flash.x;
    float side=sign(y),d=abs(y);
    float salt=.23*wash.a+.27*inkjet.a+.35*frost.r;
    float ripple=(.13+.21*flash.x)*salt-.07;
    float front=span(.0,.26,x);
    float wake=rise*sqrt(max(0.,x))*(.83+.18*side*sin(3.12*x+.51*elapsed));
    float line=d-front*(wake+.24*ripple);
    // A piece of the sky remains attached to the split even after the glass breaks.
    float reach=.51+.37*flash.w+.16*flash.x+.13*flash.y;
    float roof=min(.81*(x+.81),reach-.67*x);
    float floor0=max(-.38-.27*x-.19*flash.w,-.92+.95*(x-.41)-.12*flash.y);
    float edge=min(roof-y,y-floor0)+.054*(speck-.52);
    vec2 skyUV=vec2(.48+.23*plane.x-.024*elapsed,.51-.33*plane.y+.013*wash.g);
    float brush=texture(cloud,skyUV).r;
    float etch=texture(metal,vec2(.55+.28*plane.x-.041*elapsed,.39-.39*plane.y)).r;
    vec4 tower=texture(shore,vec2(.46+.24*plane.x-.115*elapsed,.85-.77*abs(edge)+.063*wash.g));
    vec3 glaze=mix(blue,pearl,span(.14,.76,brush));
    glaze=mix(glaze,white,span(.59,.87,brush));
    bool reverse=f>=4868.&&f<4877.;
    if(reverse)glaze=mix(rose,night,span(.39,.68,brush));
    vec3 dye=side<0.?mint:rose;
    vec3 c=mix(night,blue,span(.32,.78,speck));
    if(y<0.)c=mix(c,mix(ink,mint,span(.26,.68,tower.r)),tower.a);
    if(y>0.)c=mix(night,ink,span(.27,.8,etch));
    if(edge>-.21)c=mix(ink,blue,span(.56,.81,speck));
    if(abs(edge+.167)<.014)c=dye;
    if(edge>-.068)c=night;
    if(edge>-.046)c=dye;
    if(edge>-.021)c=white;
    if(edge>.0)c=glaze;
    // Refractions start at the rim. They advance into the cloud on each bright accent.
    if(f>=4868.){
        float slant=x+.39*side*y;
        float k=floor(3.16*slant+.18);
        float groove=fract(3.16*slant+.18);
        float open=span(k-.85,k+.5,flash.y+.48*flash.x)*span(.018,.24,d);
        float bevel=edge-(.28+.36*groove)*open;
        if(open>0.&&bevel<.0&&edge>-.64){
            vec3 pane=mix(ink,blue,span(.31,.68,etch));
            pane=mix(pane,mix(pearl,dye,brush),span(.55,.85,speck));
            if(groove>.82+.086*inkjet.r)pane=mix(ink,pearl,span(.17,.68,brush+.33*frost.b));
            if(groove<.04||abs(bevel)<.019)pane=white;
            c=pane;
        }
    }
    if(x>.0){
        float lip=front*(.029+.063*wash.r+.037*frost.a);
        if(line<lip&&edge>-.19)c=mix(ink,blue,span(.29,.65,speck));
        if(line<.84*lip&&line>-.11*front)c=mix(night,dye,span(.36,.69,speck));
        if(line<.56*lip&&line>-.072*front)c=mix(dye,white,span(.37,.68,salt));
        if(line<-.041*front)c=mix(glaze,blue,.46*span(.16,.86,speck));
        if(abs(line+.098*front)<front*(.004+.023*inkjet.a)&&salt>.38)c=white;
        float rip=d-(.025+.109*sqrt(x)+.104*(inkjet.g-.5))*front;
        if(rip<.018&&speck>.61)c=mix(ink,dye,span(.33,.69,salt));
        if(rip<.0&&speck>.67)c=white;
    }
    color=vec4(c,1.);
}
