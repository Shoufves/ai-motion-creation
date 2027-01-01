#version 330
//common
uniform sampler2D foam,bank,bend,cliffs;
uniform vec4 hub,rolls,beat,lift,bow;

// The displaced chord opens a counter-image of the side just struck.  The two
// halves share their root with the hull, but have independent edges and ink.
vec3 counter(vec3 col, vec2 p, float side){
    bool upper=side>0.;
    float t=abs(p.y);
    float root=.086-.461*hub.w;
    float phase=upper?bow.x:bow.y;
    float catch0=upper?bow.z:.32*bow.z;
    float load=max(phase,max(catch0,bow.w));
    float sway=sqrt(t)*(.92+.13*t);
    float lean=upper?.58:-.24;
    float seat=root+.26*t+.18*t*t;
    float reach=p.x-seat;
    float far=sway*(1.47*phase-1.08*catch0-.43*bow.w)+.35*t*phase;
    float near=sway*(-.54*phase+.15*catch0+.32*bow.w);
    float x=reach-.5*(near+far);
    float width=abs(far-near)*.5;
    float dry=fleck(vec2(reach*.46-.48*rolls.x,.48*t-.63*rolls.x));
    float slit=width-abs(x)-.015*dry;
    vec2 plane=vec2(reach-.37*t*t +lean*t,t-.37*reach+.29*reach*reach);
    float shift=.68*phase+.26*catch0+.45*bow.w;
    vec2 tile=mirror(vec2(.41+.43*plane.x-.21*shift,.16+.71*plane.y-.18*shift));
    vec4 city=texture(bank,tile);
    vec4 crest=texture(bend,mirror(vec2(.46*plane.x+.25*shift,.61-.62*plane.y-.19*shift)));
    float sky=texture(foam,mirror(tile+vec2(.37,-.23))).r;
    float sea=texture(bay,vec2(tile.x,.45+.54*tile.y)).r;
    vec3 paint=upper?rose:aqua;
    vec3 tint=engraved(.22+.42*sky+.29*sea,indigo,blue,ice);
    if(upper){
        // Right-side up behind the bow, reversed inside the cut.
        tint=mix(tint,engraved(.17+.79*city.r+.13*dry,indigo,rose,chalk),city.a);
    }else{
        tint=engraved(.22+.46*sea+.18*sky,indigo,blue,ice);
        tint=mix(tint,engraved(.10+.91*crest.r,indigo,aqua,chalk),crest.a);
    }
    tint=mix(tint,paint,band(slit-.055,.037));
    tint=mix(tint,indigo,band(slit-.13,.009));
    tint=mix(tint,chalk,band(slit-.01,.014));
    float gate=edge(slit)*smoothstep(.0,.21,load)*smoothstep(.0,.08,t);
    return mix(col,tint,gate);
}

vec3 rib(vec3 base,vec2 p,float index,float side,float note){
    float flow=rolls.x, load=rolls.y, fling=rolls.z, twist=rolls.w;
    float t=max(.0,side*p.y);
    float u=index*.25;
    float release=mix(fling,twist,.36*u+(side<0.?.29:.0));
    float step0=.264+pow(u,1.4)*.42;
    float coil=.166*sin(3.5*t+.64*flow+index)*t;
    float dx=.097-.47*hub.w+.08*index-.26*(1.-note);
    float bend0=(.66*t+t*t*.253)*(.39+.69*load);
    float initial=dx+t*step0+note*bend0+coil*.22;
    float aim=t*(.36+u*.59)+release*(.29*u+(.69+u*.57)*t)+.13*u;
    float shape=mix(initial,aim,release);
    float mass=.2+u;
    float power=side>0.?bow.x:bow.y;
    float clamp0=side>0.?bow.z:.36*bow.z;
    float hook=(1.63*power-1.13*clamp0)*mass*sqrt(t);
    float recoil=pow(t,.76)*(.38-.83*u)*bow.w;
    shape+=hook+recoil+.37*power*t*t*(u-.5);
    float axis=p.x-shape;
    float thickness=(.021+.068*u+.043*note+.119*release)*(.22+.99*sqrt(t));
    thickness*=1.+.57*power+.33*clamp0;
    float slide=flow*(.41+.16*side+.28*u);
    float wav=fleck(vec2(axis*.54,t*.62-slide));
    vec4 vein=texture(bend,mirror(vec2(t*.52-slide,.63-.74*axis)));
    float city=texture(cliffs,mirror(vec2(.63-.43*axis,.44-.37*t+slide))).r;
    float crease=axis+.012*wav;
    vec3 hue=index<1.?aqua:index<2.?ice:index<3.?rose:index<4.?aqua:blue;
    vec3 color0=engraved(.04+.52*city+.36*vein.r+.25*wav,indigo,blue,hue);
    float n=axis/(thickness+.003);
    color0=mix(color0,indigo,edge(.17-n));
    color0=mix(color0,hue,band(n+.47,.12+.10*note));
    color0=mix(color0,chalk,band(crease-thickness,.011));
    color0=mix(color0,chalk,band(crease+.86*thickness,.005));
    vec3 col=mix(base,color0,band(crease,thickness+.005)*edge(t));
    float break0=min(1.,.32+u+.59*fling);
    col=mix(col,hue,band(crease-thickness*1.42,.004)*edge(t)*break0);
    col=mix(col,chalk,band(crease+thickness*1.52,.002)*edge(t));
    return col;
}

void main(){
    float flow=rolls.x;
    float fling=rolls.z;
    float twist=rolls.w;
    float tilt=.53-.163*lift.z-.32*lift.x-.53*fling+.31*twist;
    vec2 q=swivel(pos-hub.xy,-tilt);
    float seaLine=q.y+.24+.29*fling;
    vec2 cloudUV=mirror(vec2(.37+.29*q.x-flow*.229,.86-.5*seaLine));
    float cloud=texture(foam,cloudUV).r;
    float water=texture(bay,vec2(mirror(vec2(q.x*.29-.81*flow,0.)).x,.48+.48*sat(-seaLine*.74))).r;
    vec4 shore=texture(bank,mirror(vec2(.34*q.x-.48*flow,.98-.72*seaLine)));
    vec3 sky=engraved(.05+.71*cloud+.14*sat(.7-q.y),indigo,blue,ice);
    vec3 sea=engraved(.24+water*.79,indigo,blue,ice);
    vec3 cit=engraved(shore.r,indigo,aqua,chalk);
    sky=mix(sky,cit,shore.a*edge(.87-seaLine)*.83);
    vec3 col=mix(sky,sea,edge(-seaLine));
    if(fling>0.){
        vec3 sun=engraved(.42+.38*cloud+.27*water,blue,ice,chalk);
        col=mix(col,sun,fling*.84);
    }
    vec2 v=swivel(pos-hub.xy,hub.z);
    float side=v.y>0.?1.:-1.;
    float z=abs(v.y);
    float grain=fleck(vec2(v.x*.09-flow,z*4.2));
    float blade=v.x+.43*hub.w-.12*rolls.y;
    float string=abs(blade-(.24+.42*rolls.y)*z*z-.22*fling*z);
    float pressure=(.62+.47*rolls.y)*sqrt(z);
    vec3 pad=engraved(.27+.14*grain+.48*water+.28*cloud,indigo,blue,aqua);
    float width=pressure*(1.-fling*.34);
    col=mix(col,pad,band(string,.48*width)*.93);
    col=mix(col,chalk,band(string-.48*width,.008));
    col=counter(col,v,side);
    for(int i=4;i>=0;i--){
        float note=i==0?1.:beat[i-1];
        col=rib(col,v,float(i),side,note);
    }
    float d=max(.0,v.x);
    float exc=(.041+rolls.y*.13+fling*.12)*d;
    float w=z-exc+.081*grain;
    float crest=texture(foam,mirror(vec2(.53*d-flow*.53,.77-.54*w))).r;
    float edge0=edge(v.x)*edge(.022*crest-w);
    vec3 trail=engraved(.32+.47*crest+.38*grain,indigo,blue,chalk);
    trail=mix(trail,side>0.?rose:aqua,band(w+.057,.027));
    trail=mix(trail,chalk,band(w,.013));
    col=mix(col,trail,edge0);
    col=mix(col,chalk,band(v.y,.007)*edge(v.x));
    page(col);
}
