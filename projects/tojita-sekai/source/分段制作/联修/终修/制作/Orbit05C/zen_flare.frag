#version 330
//ink
in vec2 plane;
out vec4 color;
uniform sampler2D image;
uniform vec4 light;
uniform float chord;
void main(){
    vec2 x=spin(-light.z)*(plane-aim.xy)/light.xy;
    float r=length(x),a=atan(x.y,x.x);
    float pull=mode==3?smoothstep(0.,5.,clock.w):0.;
    float axis=x.y;
    x.x-=pull*smoothstep(0.,.045,abs(axis))*sign(axis)*.058;
    float u=dash(x/(1.+1.61*pull));
    vec4 brush=texture(foil,vec2(.421*r-.009*clock.x,a*.796));
    float w=.48*brush.g+.23*brush.b+.29*brush.r;
    float spike=.11*w+.31*pow(w,4.);
    float core=light.w;
    float rim=core+.046+spike;
    float line=abs(axis);
    if(u>rim&&line>chord*(w+.12))discard;
    vec3 col=ice;
    if(u>core-.03 && line>chord*.29)col=mix(mint,silk,w);
    if(u>core+.047 && line>chord*.43)col=mode==3?poppy:cobalt;
    if(mode==3){
        if(u<core-.122 && clock.w<2.9)col=mix(ink,cobalt,w);
        if(f>=6153.&&u<(.84*pull+.018)){
            vec2 uv=vec2(.5)+plane/vec2(3.555556,2.);
            col=texture(image,uv).rgb;
        }
    }
    color=vec4(col,1.);
}
