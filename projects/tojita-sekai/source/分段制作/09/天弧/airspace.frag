uniform sampler2D Fjords;
vec3 airprint(vec3 rd){
    // Intersect the actual cloud skin from a camera confined to a narrow altitude band.
    vec3 planet=vec3(0.,657.,-9.);
    vec3 v=planet-camera;
    float R=651.4;
    float L=length(v);
    float h=sqrt((L-R)*(L+R));
    float b=dot(rd,v);
    float d=(b-h)/L;
    vec2 u=vec2(atan(rd.x,rd.z),asin(rd.y));
    vec3 stars=texture(Nebula,ping(vec2(.42,.61)+u*vec2(.398,.71))).rgb;
    vec3 vacuum=stars*vec3(.67,.78,1.16)+night*.53;
    float glint=exp(-4.*sq(u.x-.26));
    float glare=exp(-48.*sq(u.x-.26));
    vacuum+=vec3(.035,.135,.41)*exp(-3.*abs(d));
    vacuum=mix(vacuum,vec3(.035,.39,.98),exp(-16.*abs(d))*.76);
    vacuum=mix(vacuum,mix(vec3(.49,.97,1.),vec3(1.,.84,.93),glint),exp(-58.*abs(d)));
    float z=h*h/(max(b,h)+sqrt(max(0.,(b-h)*(b+h))));
    vec2 point=camera.xz+rd.xz*z;
    vec2 nearUV=rot(.23)*point*vec2(.041,.071)+vec2(.65,.57);
    vec2 farUV=rot(-.36)*point*vec2(.014,.025)+vec2(.44,.73);
    vec3 cirrus=texture(Stratum,ping(farUV)).rgb;
    vec3 crest=texture(Stratum,ping(nearUV)).rgb;
    vec3 foam=texture(Stratum,ping((rot(-.4)*point)*vec2(.133,.232)+.12)).rgb;
    vec3 inlets=texture(Fjords,ping(.42+rot(-.5)*point*vec2(.014,.022))).rgb;
    vec3 marine=mix(inlets,vec3(.11,.41,.81),.59);
    vec3 airglow=mix(vec3(.54,.77,.998),white,ss(.18,.96,lum(cirrus)));
    vec3 ground=mix(marine,mix(cirrus,airglow,.32),ss(.28,.7,lum(cirrus)));
    ground=mix(ground,mix(crest*.97,white,.08),ss(.52,.94,lum(crest))*.81);
    ground=mix(ground,white,.8*ss(.37,.94,lum(cirrus)+.23*(lum(foam)-.61)));
    ground=mix(ground,vec3(.5,.82,1.),.68*exp(-16.*max(d,0.)));
    ground=mix(ground,white,.82*exp(-67.*max(d,0.)));
    vec3 c=mix(vacuum,ground,ss(-.00086,.00086,d));
    c+=vec3(.7,.8,.8)*exp(-540.*abs(d));
    c+=vec3(.24,.12,.1)*glint*exp(-16.*abs(d));
    c+=vec3(.93,.71,.53)*glare*exp(-22.*abs(d));
    c+=.49*vec3(1.,.76,.62)*exp(-10.*length(vec2(.7*(u.x-.26),d)));
    return min(c,1.);
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 ray=normalize(p.x*right+p.y*down+.91*gaze);
    pixel=vec4(airprint(ray),1.);
}
