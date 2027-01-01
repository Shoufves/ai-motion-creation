#version 330
//common
uniform vec4 hub,rolls,beat;
uniform float fall;
uniform sampler2D bank,foam,bend,cliffs;

vec3 crescent(vec3 back, vec2 p, float k, float fold, float d, float swing){
    vec2 plane=swivel(p,k*3.14159+swing);
    plane.y+=.25*plane.x*plane.x;
    float flow=rolls.x;
    float t=atan(plane.y,plane.x)+3.141593;
    float a=t/4.43;
    float w=length(plane);
    float rim=.14+.47*sat(a)*d+.68*pow(max(a,0.),2.)+.34*fold;
    float dist=w-rim;
    float vp=.22+.49*fold;
    float sweep=smoothstep(.08,.73,a);
    float width=sweep*(.29+vp*(.31+.56*sat(a)));
    float j=fleck(vec2(.174*t-flow*.54,.84*dist));
    vec2 surface=vec2(.67*t/tau-flow*.45,.63+.36*dist);
    vec4 b=texture(bend,mirror(surface));
    float rocks=texture(cliffs,mirror(vec2(.217*t-flow*.47,.64+.48*dist))).r;
    float cloud=texture(foam,mirror(surface+vec2(.11,.09))).r;
    vec4 city=texture(bank,mirror(vec2(.31*t-flow*.28,.86+dist*.914)));
    vec3 process=k<.5?rose:aqua;
    vec3 dark=k<.5?indigo:blue;
    vec3 toner=engraved(.18+.41*rocks+.21*b.r+.33*j,dark,blue,ice);
    vec3 town=engraved(city.r,indigo,process,chalk);
    vec3 ink=mix(toner,town,city.a);
    float tear=j*.063+(.44-cloud)*.18;
    float under=dist+tear;
    float foil=dist-.039-.19*b.r;
    ink=mix(ink,process,band(under+.042,.057));
    ink=mix(ink,chalk,band(under,.017));
    ink=mix(ink,chalk,band(under+.125,.006));
    ink=mix(ink,indigo,band(dist+.154,.015));
    ink=mix(ink,process,band(dist+.182,.006));
    ink=mix(ink,engraved(.19+.79*cloud+.31*rocks,indigo,blue,chalk),edge(under-.013));
    ink=mix(ink,chalk,band(foil,.035)*b.a);
    float gate=band(dist+.19*width,width+.039*sweep*j);
    float lap=edge(a-.057)*edge(1.31-a);
    return mix(back,ink,gate*lap);
}

void main(){
    vec2 v=swivel(pos-hub.xy,hub.z);
    float t=(f-4420.)/26.;
    float r=rolls.x;
    float thrust=.59*fall+.32*beat.x+.72*beat.y+1.2*beat.z+1.36*beat.w;
    vec2 p=swivel(v,.32-.28*fall);
    vec2 uv=mirror(vec2(.29-.31*r+.175*pos.x,.54-.46*pos.y));
    float city=texture(cliffs,uv).r;
    float foamline=texture(foam,mirror(uv+vec2(-.38,-.15))).r;
    float sea=texture(bay,mirror(vec2(.217*pos.x-.72*r,.62-.4*pos.y))).r;
    vec3 col=engraved(.067+.41*city+.55*foamline,indigo,blue,ice);
    vec3 air=engraved(.22+.62*sea+.29*foamline,blue,ice,chalk);
    float sweeping=p.y+.37*p.x+.42*beat.w;
    col=mix(col,air,edge(sweeping-.21*foamline));
    float d=.69+.43*fall-.54*beat.x+.97*beat.y+.9*beat.z+.17*beat.w;
    float spin=.67*fall+.12*t+.23*beat.x+.57*beat.y+.26*beat.z+.45*beat.w;
    col=crescent(col,p,1.,beat.x+.7*beat.z,d,spin);
    col=crescent(col,p,0.,.38*fall+.17*beat.y+.82*beat.w,d,-.22+spin);
    // Four quick copperplate leaves print off the turning tide.
    for(int i=3;i>=0;--i){
        float a=beat[i];
        if(a<=0.)continue;
        float side=i%2==0?1.:-1.;
        float width=1.91+.59*float(i)+1.26*a;
        vec2 pt=swivel(v,side*(.51-.37*a-.16*beat.w+.15*float(i)));
        float x=pt.x/width;
        float shape=sin(sat(x)*3.14159);
        float reach=side*pt.y-.21*width*shape;
        float y=reach-.38*sqrt(sat(x))-.12*float(i)*shape;
        float blade=.124*width*pow(max(shape,.0),1.56)-abs(y);
        vec3 mid=i==0?rose:i==1?aqua:i==2?blue:ice;
        vec3 wc=engraved(.56*city+.38*sea,indigo,mid,chalk);
        wc=mix(wc,mid,band(blade-.03,.025));
        wc=mix(wc,chalk,band(blade-.07,.007));
        col=mix(col,wc,edge(blade)*edge(a-x)*step(.0,x));
    }
    float wear=fleck(vec2(.12*v.x-1.3*r,21.*v.y));
    float point=1.-smoothstep(.48,2.4,v.x+wear*.29);
    float waterline=(.008+.005*thrust+.012*wear)*point;
    float tail=v.y+.013*v.x*v.x+.027*wear*point;
    col=mix(col,indigo,band(tail,waterline+.007*point)*edge(v.x)*point);
    col=mix(col,chalk,band(tail,waterline)*edge(v.x)*point);
    page(col);
}
