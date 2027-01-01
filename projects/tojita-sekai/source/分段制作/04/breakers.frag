#version 330
//common
in vec2 pos,uv;
out vec4 color;
void main(){
    vec2 p=pos-aim.xy;
    float x=max(p.x,0.);
    float s=f-5395.;
    float curl=.018*x*x*sin(.54*x+.077*s);
    float k=.11+.069*x;
    float v=p.y-x*.062-curl;
    float y=abs(v);
    vec4 a=texture(foil,vec2(.19*x-.087*s,.66*v+.08*x));
    vec4 b=texture(foil,vec2(.056*x-.024*s,.32*pos.y));
    vec3 c=texture(art,uv).rgb;
    float ink0=.31*a.b+.34*a.g+.49*b.b;
    float height=x*(.037+.036*a.a+.034*sin(.081*s));
    float w=height*(.58+.71*b.r);
    float front=abs(v)+.04*a.g;
    if(p.x>.014){
        float slope=sign(v);
        vec3 plate=slope<0.?mint:rose;
        if(front<height*1.7)c=mix(c,plate,ramp(.22,.62,ink0));
        if(front<w*.88+.024)c=night;
        if(y<w*.66)c=white;
        if(y<w*.41)c=mix(white,mint,ramp(.48,.87,a.g));
        if(abs(front-w)<.021&&a.r>.11)c=white;
        if(y<x*.014)c=mix(white,rose,ramp(.037,.071,y));
        if(x>.43&&abs(y-height*1.74)<x*.012&&ink0>.49)c=plate;
    }
    color=vec4(c,1.);
}
