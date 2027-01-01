#version 330
//sky05
//paper
uniform sampler2D moon;
in vec2 screen;
out vec4 color;
void main(){
    // The horizon in the engraved moon is already the horizon ahead, not a new plate.
    float t=(f-5853.)/7.;
    float k=1.-t;
    vec2 origin=vec2(-.38,.37);
    float radius=.71;
    vec2 q=rot(.35*k)*(screen-origin-vec2(.52,-.16)*k);
    q*=1.+1.48*k;
    vec2 uv=(q+origin)*vec2(.28125,.5)+.5;
    vec3 c=texture(moon,uv).rgb;
    float edge=length(q)-radius;
    float window=q.x+.38*q.y-.26*cos(4.77*q.y-.1)-1.54*k+.83+.035*(texture(foil,q).r-.52);
    if(edge>.014||window<0.)discard;
    if(edge>-.023)c=milk;
    if(edge>-.008)c=blue;
    if(window<.037)c=mix(copper,milk,step(.014,window));
    color=vec4(c,1.);
}
