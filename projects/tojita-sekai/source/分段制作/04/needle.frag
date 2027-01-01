#version 330
//common
uniform sampler2D underneath;
uniform vec4 impulse;
in vec2 plane;
out vec4 color;
void main(){
    vec3 c=texture(underneath,plane*vec2(.28125,.5)+.5).rgb;
    vec2 p=rot(-impulse.z)*(plane-impulse.xy);
    float z=impulse.w;
    vec2 q=p/z;
    float u=q.x,v=q.y;
    float root=ramp(.035,.86,u);
    float t=(f-5030.)*.084;
    vec4 wash=texture(foil,vec2(.26*u-t*.62,.16*v+.08*t));
    vec4 paint=texture(foil,vec2(.065*u-t*.109+.02*wash.g,.26*v));
    float hill=texture(litho,vec2(.53+.18*plane.x,.57-.41*plane.y)).r;
    float dust=.58*wash.r+.54*paint.a;
    float foot=abs(v-.05*sin(2.*u))-(.028+.13*u+.063*paint.a);
    if(u>-.36&&foot<.0)c=night;
    float wake=abs(v+.019+.044*sin(u*2.3+.4*t))-.045-.124*u;
    if(u>.03&&wake<.0)c=mix(white,mint,ramp(.19,.94,dust));
    if(wake<-.031&&wake>-.044&&u>.24)c=rose;
    float side=v<0.?-1.:1.;
    float echo=abs(v)-(.073+.21*u+.12*paint.r+.08*wash.r);
    if(u>.12&&abs(echo)<.073*dust)c=side<0.?sky:rose;
    float throw0=ramp(5034.,5044.,f);
    if(abs(v)>.08+.22*u&&u>.0){
        float foam=abs(v)-(.21+u*(.29+.13*side*throw0)+.49*wash.r+.23*paint.b-.33+.34*throw0);
        float f0=abs(v)-(.07+.15*u);
        if(foam<0.&&abs(v)<u*.86){
            c=side<.0?mix(night,sky,ramp(.36,.55,dust)):mix(rose,berry,ramp(.29,.77,hill));
            if(foam>-.13-.15*paint.r)c=mix(white,mint,dust*.34);
            if(f0<.14)c=night;
            if(abs(f0-.17)<.038)c=white;
        }
    }
    if(u>.16){
        float line=(abs(v)-.086-u*(.092+.057*side))/(.042*u+.081);
        if(line<.0&&abs(v)<u*.44)c=night;
        if(line<-.26&&abs(v)<u*.4)c=white;
        if(line<-1.4&&side>.0&&abs(v)<u*.4)c=mix(pearl,rose,ramp(.31,.54,dust));
    }
    color=vec4(mix(texture(underneath,plane*vec2(.28125,.5)+.5).rgb,c,root),1.);
}
