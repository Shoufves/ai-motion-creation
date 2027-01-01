#version 330
//sky05
uniform sampler2D negative;
uniform vec4 cam,ride,wave;
in vec2 screen;
out vec4 color;
void main(){
    vec3 c=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    float v=ss(6023.5,6031.,f);
    vec2 p=screen-cam.xy;
    float w=.44*v+.81*wave.w;
    vec2 q=rot(.21)*p;
    float d=dm(q.x*1.55,q.y)/max(.0001,w);
    c=mix(c,blue,ss(.129,.024,abs(d-1.)));
    c=mix(c,ice,ss(.999,.941,d));
    c+=vec3(.2,.47,.77)*exp(-4.*d)*v;
    color=vec4(c,1.);
}
