#version 330
//common
uniform float hand;
in vec4 uv;
in vec3 W;
in float lift;
out vec4 color;
void main(){
    float u=uv.x,v=uv.y,h=uv.z;
    vec4 a=texture(foil,vec2(W.x*.19+.093*f,.31*W.z+v*.11));
    vec4 b=texture(foil,vec2(u*3.7-.033*f,h+.18*v));
    float dry=.52*a.g+.24*a.a+.43*b.b;
    float strike=ramp(.13,.76,dry);
    vec3 c=white;
    if(slab==0){
        float edge=v+.14*a.b+.11*b.b;
        if(edge>1.06||dry<.087+.47*v)discard;
        if(h>.41+.54*a.r+.036*dry)discard;
        c=mix(ink,sky,strike);
        if(edge>.37)c=mix(steel,hand>0.?mint:pearl,strike);
        if(edge>.65)c=mix(c,white,ramp(.21,.63,dry));
        if(edge>.89)c=mix(white,mint,.42*b.a);
        if(edge<.35&&dry>.67)c=white;
    }else if(slab==1){
        if(uv.z>.73+.24*b.r||dry<.48||uv.w<.31)discard;
        c=uv.w>.19?white:mint;
    }else if(slab==2){
        float friction=lift*ramp(.95,.05,u);
        if(dry<friction*.64&&v>.34)discard;
        c=mix(ink,steel,strike);
        if(v>.19)c=h<.5?mint:h<2.4?white:h<3.6?rose:night;
        if(h>3.5&&v>.34)c=mix(rose,white,.84*strike);
        if(v>.81)c=white;
        if(h>1.5&&abs(v-.66)<.05)c=night;
        if(dry>.52&&friction>.08)c=mix(mint,white,strike);
    }else if(slab==3){
        if(lift<.11||dry<.74-.14*lift||uv.w<.42)discard;
        c=uv.w>.19?white:mint;
    }else{
        float e=h+.32*(u-.33);
        c=mix(steel,white,ramp(-.94,-.31,e));
        if(e>.29)c=mix(ink,sky,.42*a.b);
        if(e>.59)c=night;
        if(e>.78)c=white;
        if(abs(e-.43)<.056)c=mint;
        if(abs(u-.213-.047*h)<.071&&e>-.19)c=rose;
        if(1.-abs(lift)<.024&&e<-.71)c=night;
    }
    color=vec4(c,1.);
}
