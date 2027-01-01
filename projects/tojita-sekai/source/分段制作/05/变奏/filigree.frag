#version 330
//sky05
//paper
in vec2 uv;
flat in vec4 key;
uniform vec4 ride,wave;
uniform int layer,page;
uniform sampler2D mirror,city,veins;
out vec4 color;
void main(){
    vec2 p=uv;
    float gain=key.w;
    if(layer==2)p/=max(.001,gain);
    float v=(p.y+.96)/1.9;
    float w=1.48*sqrt(max(.0,1.-sq(1.74*v-.73)))*pow(max(.0,1.-v),.69)*ss(.0,.22,v);
    if(v<=.0||v>=1.||abs(p.x)>w)discard;
    float d=p.x/w;
    float h=sqrt(max(.0,1.-d*d));
    vec2 q=vec2(.5)+vec2(.24*d+.03*p.y,.38*p.y);
    vec4 m=texture(foil,p*vec2(.39,.08)+key.xy);
    vec4 a=texture(filament,p*.46+key.zx);
    vec4 t=texture(city,q);
    float shade=.47*t.r+.22*m.b+.34*a.g+.13*h;
    float edge=d+.105*m.g;
    vec3 col=glacier(shade);
    vec3 tint=key.x<.32?signal:copper;
    if(page==0){
        col=shade<.45?Prussian:shade<.61?blue:milk;
        if(d<-.81||d>.93)col=tint;
        if(v<.19)col=ink;
    }else{
        vec3 glass=texture(mirror,q+vec2(.17*sin(v*5.),.04*key.x)).rgb;
        if(gain<0.){
            // Sample through the trailing face along the refracted flight vector.
            vec2 a0=q+vec2(.17*sin(v*5.),.04*key.x);
            vec2 sweep=vec2(.106,.022)*(-gain)*ss(-.7,.9,d);
            vec3 caustic=vec3(0.);
            for(int j=1;j<=6;j++)
                caustic+=texture(mirror,a0+sweep*(float(j)/6.)).rgb;
            glass=mix(glass,caustic/6.,.69);
            if(d>.36&&d<.9)glass.b=max(glass.b,texture(mirror,a0+sweep).b);
        }
        col=mix(chalk(shade+.02),glass,.46);
        if(d<-.57)col=lith(shade-.21,ink,blue,tint,milk);
        else if(d<-.34)col=glacier(shade-.29);
        if(abs(edge-.67)<.16)col=ice;
        if(abs(edge+.69)<.082)col=tint;
    }
    if(layer==2){
        vec2 k=.5+vec2(.486*d,-.434*p.y);
        vec4 l=texture(veins,k);
        col=mix(blue,Prussian,h*.87);
        if(l.a>.19||shade>.68)col=mix(azure,milk,ss(.6,.81,shade+l.g));
        if(page==2&&abs(d)<.83){
            col=mix(blue,mix(fog,milk,.71),ss(.64,.74,shade+.26*l.g));
            if(abs(d)<.63&&t.r<.64)col=mix(Prussian,blue,shade*.74);
        }
        if(ride.w>1.2&&h>.55&&shade<.65)col=mix(milk,pale,.33);
        if(ride.w>2.1&&d<.21&&d>-.76&&l.g>.31)col=Prussian;
        if(ride.w>3.4&&abs(d-.14)<.22)col=blue;
        if(ride.w>3.8&&abs(d-.14)<.082)col=mix(copper,milk,h);
        if(ride.w>4.&&d<-.02&&shade>.51)col=Prussian;
        if(abs(d)>.86)col=signal;
    }
    if(abs(d)>.942)col=Prussian;
    if(abs(d+.84)<.036)col=milk;
    if(layer==0)col=mix(col,fog,.58);
    color=vec4(col,1.);
}
