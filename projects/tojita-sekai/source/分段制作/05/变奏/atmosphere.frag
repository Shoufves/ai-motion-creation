#version 330
//sky05
//paper
in vec2 screen;
uniform sampler2D fern,city;
uniform vec4 cam,ride,wave;
uniform int page;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec2 q=p*vec2(.19,.29)/(1.+.0017*ride.x)+vec2(.46,.41+.041*ride.y);
    vec4 a=texture(filament,q),g=texture(paint,q*.71);
    vec4 b=texture(foil,q*vec2(1.64,2.17)+g.gr*.071);
    vec3 paper=lightroom(q*2.63);
    float k=.39*a.r+.32*a.a+.26*b.b+.24*a.g;
    float h=p.y-.21*sin(p.x*1.8)-.32*p.x+.27*(a.g-.5);
    vec3 c=paper;
    if(page==8){
        vec2 uv=p*vec2(.351,-.47)+vec2(.47,.49);
        vec4 glow=texture(fern,uv);
        float gap=-p.x+.37*p.y-.31*sin(2.*p.y)+.42*(k-.62);
        c=mix(paper,chalk(.19+.66*k),ss(.86,.07,abs(gap)));
        if(abs(gap)<.48&&k>.44)c=glacier(k*.81);
        if(abs(gap)<.13)c=mix(blue,Prussian,k);
        if(abs(uv.x-.5)<.49&&abs(uv.y-.5)<.49&&glow.a>.28&&ride.y<.51)c=mix(ice,copper,glow.g);
    }else if(page==9){
        vec2 u=rot(.42)*p;
        float body=length(u+vec2(.34,3.8))-3.74;
        vec4 l=texture(city,.5+u*vec2(.19,-.36));
        float y=body+.21*(g.b-.4)+.14*(a.a-.6);
        c=mix(paper,chalk(.49*k+.27*l.r),ss(.76,.07,abs(y)));
        if(body<-.12)c=mix(blue,fog,ss(.34,.71,k+.061*l.b));
        if(abs(body)<.034)c=Prussian;
        if(abs(body)<.018)c=milk;
        if(abs(body-.18)<.009)c=copper;
    }else if(page==10){
        float d=length(p*vec2(.91,1.39));
        vec2 uv=p*.154+vec2(.73,.52);
        vec4 cl=texture(cloud,uv);
        c=mix(paper,chalk(.51*k+.31*cl.r),ss(.93,.06,d));
        c=mix(c,blue,ss(.38,.04,d)*(.63+.24*k));
        c=core(p,c,.134+.14*wave.z,.1,.23);
    }else{
        float arc=p.y+.034*p.x*p.x-.008;
        float gap=abs(arc);
        vec2 uv=vec2(.51+.212*p.x,.227-arc*.583-.009*ride.y-.156*(1.-wave.x));
        vec4 cl=texture(cloud,uv);
        float edge=ss(.5,.36,abs(uv.x-.5));
        vec3 sky=mix(paper,vec3(.574,.811,.99),ss(.18,.97,p.y)*.67);
        sky+=.035*(b.g-.48);
        vec3 lower=chalk(.22+.64*cl.r+.072*k);
        lower=mix(lower,milk,ss(.4,.83,cl.g));
        sky=mix(sky,lower,ss(-.071,-.52,arc)*cl.a*edge);
        float haze=ss(.54,.0,gap)*(.24+.38*g.r+.46*a.b);
        sky=mix(sky,vec3(.107,.476,.946),haze*.54);
        sky=mix(sky,blue,.62*exp(-36.*gap));
        sky=mix(sky,ice,ss(.006,.0003,gap));
        sky+=vec3(.14,.16,.18)*exp(-6.*length(p*vec2(.64,1.32)));
        c=sky;
    }
    color=vec4(c,1.);
}
