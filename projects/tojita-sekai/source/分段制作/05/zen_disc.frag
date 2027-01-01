#version 330
//ink
in vec2 pos;
out vec4 color;
uniform vec4 globe,part;
void main(){
    float id=part.x, m=abs(id), k=clock.x*.0031;
    vec2 p=pos;
    float r=length(p), a=atan(p.y,p.x);
    float d=r-1.;
    vec3 side=mod(m,2.)>.1?mint:poppy;
    vec3 edge=mod(m,2.)>.1?cobalt:jade;
    float tilt=.182+.1*wave(id*2.3);
    float o=length(p*vec2(1.,1./tilt))+.08*p.x;
    bool flatbed=mode==1;
    bool belt=m<.5;
    vec4 chip=texture(foil,vec2(.14*p.x+id,.47*p.y-f*.0012));
    vec4 glint=texture(foil,vec2(r*.59-k,a*.638));
    float shine=chip.r*.14+glint.a*.24+glint.g*.19;
    bool under=p.y<0.;
    bool track=belt&&(o>1.25&&o<2.44)&&(d>0.||under);
    if (d>.143+shine*.32&&!track)discard;
    float h=sqrt(max(.0001,1.-r*r));
    vec2 n=(p*vec2(.88,1.)+.13*h)/(.765+.735*h);
    vec2 uv=.5+.411*spin((id*.721)+.001*f)*n;
    float c=texture(cloud,uv).r;
    float e=texture(marble,vec2(.51,.48)+spin(k)*n*.302).r;
    float streak=texture(cuttings,vec2(.55,.5)+spin(.6)*n*.302).r;
    float pol=.41*chip.a+.18*e+.32*streak+.24*c;
    float bend=sin(1.31*id-.88);
    float phase=flatbed?.77*sin(.7*id+.27*part.z-.9):.43*bend-.73;
    float le=p.x*.86+p.y*.51+phase*h*1.58;
    if(flatbed) le=p.x*.97+p.y*.24+phase*h*1.91;
    float light=le+.55*pol+.05*chip.g-.28;
    vec3 col=mix(midnight,ink,.36+.71*pol);
    if(d<0.) {
        col=mix(col,cobalt,smoothstep(.38,.53,pol+.06*chip.g));
        if(light>-.21) col=mix(ink,side,smoothstep(-.18,-.08,light));
        if(light>-.071) col=mix(edge,mint,.11+.92*pol);
        if(light>.13) col=mix(cobalt,silk,smoothstep(.19,.42,pol));
        if(light>.5||light>.02&&pol>.51)col=ice;
        if(m>.5 && !flatbed){
            float isotherm=le+.61*e+.13*streak-.47;
            float seam=sin(42.*isotherm+chip.g);
            if(isotherm<-.05) {
                col=mix(midnight,ink,smoothstep(.27,.74,pol));
                if(pol>.61) col=mix(ink,cobalt,smoothstep(.61,.83,pol));
                if(pol>.764)col=side;
                if(pol>.825)col=ice;
                if(seam>.86&&pol>.53)col=mix(col,jade,.36);
            }else {
                col=mix(cobalt,side,smoothstep(.09,.38,isotherm));
                if(isotherm<-.015 || seam>.78&&pol>.49)col=silk;
                if(isotherm>.4)col=mix(side,ice,smoothstep(.37,.65,pol));
                if(isotherm>.62)col=ice;
            }
            if(d>-.116&&d<-.065)col=mix(col,side,.27*wave(343.*r));
            if(m==3.||m==11.){
                if(d>-.031)col=ice;
                if(sin(193.*r+e*.5)>.81+.06*chip.g&&r>.71)col=mix(col,side,.69);
            }
        }
        if (m==0.) {
            float delta=flatbed?abs(2.-part.z*.69):0.;
            vec2 source=p-vec2(.2*delta,.11*delta);
            float rim=length(source);
            col=mix(midnight,ink,pol+.15*streak);
            if(pol>.586)col=mix(ink,cobalt,pol);
            if(!flatbed && dash(p*vec2(1.07,.77))<.57)col=ice;
            if(flatbed && part.z<2.1 && dash(p*vec2(1.07,.77))<.57-.13*part.z)col=ice;
            if(rim>.93+.042*chip.g)col=mint;
            if(rim>.963+.018*chip.r)col=ice;
            if(flatbed && part.z>2.1){
                vec2 h0=spin(-.25)*p;
                float aperture=dash(h0*vec2(1.29,.68));
                if (aperture<.47+.094*part.z+.84*part.w)col=poppy;
                if (aperture<.33+.103*part.z+.84*part.w)col=ice;
            }
        }
        if(d>-.032)col=mix(side,ice,.55+.42*le);
    } else {
        float tongue=max(0.,.61+.37*sin(a+1.5))*(.33*shine*shine+.38*pow(glint.b,4.));
        if(m>.5&&!flatbed&&d>.05&&d>tongue&&!track)discard;
        if(d<.021) col=ice;
        else if(d<.037+.085*shine)col=side;
        else if(d<.064+tongue && glint.g>.37)col=mix(col,side,.7);
        else if(abs(d-.11-.038*shine)<.005&&glint.a>.28)col=ice;
        else if(!track)discard;
    }
    if(track) {
        float u=o+.014*chip.g;
        if(u<1.31||abs(u-1.893)<.013||abs(u-2.081)<.031)col=ice;
        else if(u<1.72) {
            col=mix(ink,cobalt,.93*chip.a);
            if(u<1.38||u>1.57)col=side;
            if(u<1.33||u>1.62+chip.r*.08)col=ice;
            if(sin(98.*u)>.77&&u<1.57)col=mint;
        } else if (u>2.23&&u<2.39&&glint.g>.36)col=mix(side,ice,chip.r);
        else if (d>.106)discard;
    }
    color=vec4(col+.053*(chip.g-.45),1.);
}
