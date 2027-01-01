#version 330
//sky05
//paper
uniform sampler2D original;
uniform int kind;
uniform vec4 cam,ride;
in vec2 screen;
out vec4 color;
void main(){
    float dt=f-(kind==0?6001.:6563.);
    bool pump=dt>=13.;
    if(pump)dt-=13.;
    vec2 uv=.5+screen*vec2(.28125,.5);
    vec3 C=texture(original,uv).rgb;
    float y=dot(C,vec3(.21,.72,.07));
    vec2 p=screen;
    vec4 grain=texture(filament,p*.35+vec2(.38,.19));
    float seam=kind==0?p.x-.24*sin(2.48*p.y-.18)-.09+.13*p.y:
          p.x-.31*p.y+.11*sin(3.*p.y)+.17*(grain.r-.48);
    float k=sq(p.y+.03);
    float belly=sqrt(max(0.,1.-k));
    float face=(kind==0?.604:.463)*(.18+.82*belly);
    if(pump){
        float half0=.089+.106*dt*dt;
        float x=abs(seam)-half0;
        if(x>.0&&x<.34-.065*dt){
            C=y>.54?blue:milk;
            if(x>.15)C=mix(blue,ice,pin(p,.347));
            if(x<.027||x>.313-.065*dt)C=kind==0?signal:copper;
        }
    }else{
        float z=seam+.026*(grain.g-.4);
        float edge=abs(z)-face*(1.-.033*dt);
        if(edge<.0){
            vec2 src=vec2(.5)+vec2(p.x-.122*z,p.y)*vec2(.28125,.5);
            float im=dot(texture(original,src).rgb,vec3(.21,.72,.07));
            C=im>.57?Prussian:milk;
            if(abs(z)<face*.56&&im>.41)C=mix(blue,Prussian,pin(screen,.21));
            if(abs(z)<.054*belly+.004)C=milk;
            if(z<.0&&z>-.013)C=kind==0?copper:rose;
            if(edge>-.026)C=kind==0?copper:signal;
        }
        if(abs(edge-.032)<.012&&belly>.34)C=Prussian;
    }
    color=vec4(C,1.);
}
