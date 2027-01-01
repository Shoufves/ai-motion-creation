#version 330
//sky05
//paper
in vec3 uv;
flat in float blade;
uniform vec4 stroke;
uniform sampler2D city;
out vec4 color;
void main(){
    float n=stroke.x;
    vec2 p=uv.xy;
    vec4 a=texture(foil,p*vec2(2.41,.431)+.03*blade);
    vec4 b=texture(filament,p*vec2(1.28,.34)+.11*n);
    vec4 block=texture(city,p*vec2(.94,-.89)+vec2(.034,.959));
    float v=p.y+.071*(a.r-.4)+.058*(b.r-.57);
    float g=.33*block.r+.46*a.r+.31*b.g;
    vec3 c=mix(Prussian,blue,.46+.44*sin(p.x*43.+v*.6));
    vec3 accent=mod(n,2.)<.1?copper:signal;
    if(blade>=3.){
        float q=hash(blade*4.+n);
        if(g<.31||a.g<.11)discard;
        c=q<.29?accent:q>.85?milk:blue;
    }else{
        if(v<.042||v>.96)discard;
        if(v>.84)c=milk;
        if(v<.19)c=ice;
        if(v>.757&&v<.81)c=accent;
        if(v<.141)c=Prussian;
        if(v>.24&&v<.71){
            if(g>.616)c=mix(blue,azure,ss(.52,.79,g));
            if(block.r>.647&&block.g>.45)c=mix(ice,fog,g);
            if(a.g>.61&&v>.53)c=ice;
            if(n>1.&&sin(53.*v+4.*p.x)>.84)c=mix(milk,c,ss(.38,.62,g));
        }
        if(blade==1.&&v>.33)c=v<.38?accent:milk;
        if(blade==2.)c=v<.71?blue:accent;
    }
    color=vec4(c,1.);
}
