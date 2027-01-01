#version 330
//sky05
in vec2 screen;
uniform sampler2D negative,bolt;
uniform vec4 cam,ride,wave;
uniform int plate;
out vec4 color;
void main(){
    vec2 p=screen-cam.xy;
    vec4 g=texture(paint,p*.31+.018*ride.w);
    float m=floor(ride.w+.12);
    vec3 c=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    float l=dot(c,vec3(.24,.61,.15))+.086*(g.b-.55);
    float d;
    if(plate==0)d=length(rot(.91)*p-vec2(4.16-.27*m+.51*wave.w,.0))-4.29;
    else if(plate==1)d=p.x-.24*p.y+.37*sin(p.y*2.81-.26*m)+.18*m-.31;
    else if(plate==2)d=p.y-.16*sq(p.x)+.36*p.x+.16*m-.56;
    else d=p.y+.31*p.x-.27*sq(p.x)+.18*m-.61;
    d+=.043*(g.b-.52);
    vec3 a=mix(ink,ice,ss(.37,.416,l));
    vec3 b=mix(ice,blue,ss(.47,.512,l));
    vec3 e=mix(rose,ink,ss(.41,.45,l));
    vec3 v=mix(blue,leaf,ss(.35,.41,l));
    if(plate==0){
        if(d<-.02)c=b;
        else if(d>.49)c=mix(ink,rose,ss(.41,.46,l));
        if(abs(d)<.039)c=sun;
        if(d<-.79)c=mix(c,rose,ss(.29,.48,l));
    }else if(plate==1){
        c=d<0.?e:b;
        if(abs(d)<.29)c=lith(l,ink,violet,leaf,ice);
        if(d<-.71)c=a;
    }else if(plate==2){
        float j=ride.z;
        vec2 q=rot(-.53+.084*ride.w)*(screen-vec2(-.62+.19*ride.w,.08-.092*ride.w));
        vec2 uv=q*vec2(.27,-.36)/(1.+1.81*wave.w)+vec2(.5,.472+.25*wave.w);
        vec4 t=texture(bolt,uv);
        float r=length(vec2(1.,1.26)*q+vec2(-.68,.51));
        float rim=r-1.134-.056*ride.w;
        c=mix(ink,blue,ss(.06,.87,l));
        if(rim<.0)c=mix(ice,mix(leaf,pale,g.r),ss(.34,.65,l));
        if(abs(rim)<.04)c=rose;
        if(m>=3.&&m<5.)c=rim>.0?mix(rose,ink,ss(.37,.74,l)):mix(ink,blue,ss(.33,.94,l));
        if(m>=5.)c=rim<.0?mix(rose,ink,ss(.44,.92,l)):ice;
        vec3 branch=rim>.0?leaf:blue;
        if(m>=3.)branch=mix(leaf,ice,t.r);
        if(m>=5.&&rim>.0)branch=ink;
        c=mix(c,branch,t.a*ss(t.g-.12,t.g,.26+ride.w*.14));
        c=mix(c,rose,t.a*ss(.18,.01,abs(t.g-.16*ride.w)));
    }else{
        float k=ss(6557.,6563.,f);
        vec2 q=rot(.63-.11*ride.w)*p;
        vec4 t=texture(bolt,q*vec2(.26,-.347)/(.68+.14*ride.w)+vec2(.5,.59));
        float split=q.x+.175*sq(q.y)+.068*(g.g-.48);
        float w=.041+.054*m+.73*wave.w;
        if(abs(split)<w)c=mix(ink,mix(leaf,ice,t.b),t.a);
        if(abs(abs(split)-w)<.025)c=rose;
        if(m>=3.&&abs(split)>w)c=mix(blue,ice,ss(.49,.83,l));
        if(m>=5.&&abs(split)>w)c=mix(ink,rose,ss(.56,.85,l));
        if(m>=6.)c=mix(c,ice,.27*ss(1.11,.03,abs(split))*wave.w);
    }
    color=vec4(c+.04*(g.a-.51),1.);
}
