#version 330
//ink
in vec3 uvw;
flat in vec2 group0;
out vec4 color;
void main(){
    float z=uvw.x,v=uvw.y,d=uvw.z;
    if(d>19.)discard;
    float side=group0.x,rib=group0.y;
    float fiber=texture(foil,vec2(.19*z,1.32*v+.321*side)).g;
    float dim=texture(cuttings,vec2(.48+.37*sin(.312*z+side),.141+.58*v)).r;
    float br=.57*fiber+.43*dim;
    vec3 accent=side<.5?vec3(1.,.119,.293):vec3(.019,.847,.827);
    vec3 c=accent;
    if(rib<.5){
        if(v<.14+.07*br)c=ice;
        if(v>.78+.18*br)c=ice;
        if(v>.943)c=midnight;
        if(side<.5&&v>.24&&v<.69&&br>.72)c=ice;
    }else if(rib<1.5){
        c=side<.5?ice:cobalt;
    }else if(rib<2.5){
        c=side<.5?midnight:ice;
        if(fract(z*.78+.029*v)>.46)c=ice;
    }else{
        if(side>.5)discard;
        c=br>.61?ice:accent;
    }
    color=vec4(c,1.);
}
