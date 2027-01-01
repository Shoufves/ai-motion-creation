#version 330
//sky05
//paper
in vec3 world,local;
flat in vec3 seed;
uniform vec4 ride,wave;
uniform int layer;
out vec4 color;
void main(){
    vec2 p=local.xy;
    vec4 a=texture(foil,p*vec2(2.74,.83)+seed.yz);
    vec4 b=texture(filament,p*vec2(3.1,.71)+.16*a.rb+seed.xy);
    vec4 l=texture(paint,p*vec2(2.24,.51)+.13*b.rg);
    float e=.31*a.r+.23*b.g+.26*l.b+.35*a.a;
    float q=p.y+.06*(a.b-.51);
    float edge=.22+.55*e+.23*pow(sin(3.1415*p.x),2.);
    if(q>edge||q<.047)discard;
    float light=sin(12.*p.y-17.*p.x+4.*seed.x);
    vec3 accent=seed.x>.54?signal:copper;
    vec3 c=chalk(.49*e+.21+.26*light);
    float n=floor(ride.w+.65);
    if(q<.37&&e<.73)c=mix(blue,Prussian,.41*light+.31);
    if(q<.168)c=mix(azure,copper,.32);
    if(q<.103)c=milk;
    if(abs(q-.43)<.018+.021*l.r)c=accent;
    if(layer==1)c=chalk(.67*e+.25+.13*light);
    if(layer==2)c=seed.y<.36?accent:seed.y<.49?Prussian:milk;
    float pressure=ss(.0,.91,ride.y);
    if(mod(n+floor(seed.z*5.),3.)<1.&&layer!=2&&q>.21){
        if(e>.64)c=milk;
        else if(e<.52)c=blue;
    }
    if(layer==0){
        if(q<.33&&e>.58)c=mix(blue,Prussian,ss(.51,.89,e));
        if(q>.36&&q<.384)c=Prussian;
        c=mix(c,milk,.13*pressure*ss(.06,.48,q));
    }
    color=vec4(mix(c,fog,ss(24.,63.,local.z)*.71),1.);
}
