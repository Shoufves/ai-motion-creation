#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform sampler2D bolt;
uniform int page;
in vec2 screen;
out vec4 color;
void main(){
    float t=ride.y;
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec2 tc=p*vec2(.184,.262)/(1.+.0017*ride.x)+vec2(.46,.41+.041*t);
    vec4 a=texture(filament,tc),g=texture(paint,tc*.71);
    vec4 v=texture(foil,tc*vec2(1.64,2.17)+g.gr*.071);
    float k=.39*a.r+.32*a.a+.26*v.b+.24*a.g;
    float h=p.y-.21*sin(p.x*1.8)-.32*p.x+.27*(a.g-.5);
    vec3 c=deepPrint(p,ride.x*.04,.13)*.61;
    vec3 gas=lith(k,blue,violet,rose,ice);
    c=mix(c,gas,ss(1.43,.0,abs(h))*ss(.26,.85,k)*.81);
    if(page==8){
        vec2 q=p*vec2(.63,.43)+vec2(.47,.49);
        vec4 l=texture(bolt,q);
        vec3 dark=lith(.67*k,ink,blue,azure,ice);
        c=mix(c,dark,.54);
        c=mix(c,mix(ice,leaf,l.g),l.a*ss(.4,.0,t)*ss(.43,.13,abs(h)));
    }else if(page==9){
        vec3 nacre=lith(.73*k,ink,blue,violet,ice);
        c=mix(c,nacre,.25);
        c+=vec3(.46,.81,.754)*exp(-8.*abs(h))*ss(.34,.98,k);
    }else if(page==10){
        float d=length(p*vec2(.68,1.34));
        float rise=wave.y+.41*wave.z;
        c=mix(c,glacier(k*.79),.52);
        c=mix(c,mix(azure,ice,ss(.18,.84,k)),ss(1.15,0.,d)*rise*.65);
        c+=vec3(.34,.67,.76)*exp(-3.4*d);
    }else{
        float b=wave.x;
        float arc=p.y+.034*p.x*p.x-.008;
        float sea=abs(arc);
        float haze=ss(.51,.0,sea)*(.14+.35*g.r+.51*a.b);
        vec3 sky=mix(ink,blue,ss(.83,-.11,p.y)*.78);
        sky=mix(sky,vec3(.53,.821,.949),ss(.22,-1.12,p.y)*.87);
        sky+=.082*(v.g-.47)+.045*(a.g-.37);
        sky=mix(sky,vec3(.652,.817,.996),haze);
        sky+=vec3(.494,.272,.101)*exp(-7.4*sea);
        // The pitched entry needs extra cloud below the old horizon. Track
        // the plate rigidly, returning to the old framing as the pitch settles.
        vec2 uv=vec2(.54+.219*p.x,.241-arc*.68-.008*t-.193*(1.-b));
        vec4 cloudlet=texture(cloud,uv);
        sky=mix(sky,glacier(.34+.51*cloudlet.r),cloudlet.a*ss(-.09,-.54,arc)*.82);
        sky+=vec3(.22,.34,.57)*exp(-4.13*length(p*vec2(.61,1.31)));
        sky=mix(sky,ice,ss(.004,.0001,sea));
        c=mix(c,sky,.54+.46*b);
    }
    color=vec4(c,1.);
}
