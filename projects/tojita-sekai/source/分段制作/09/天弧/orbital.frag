uniform vec3 pos,viewX,viewY,viewZ;
uniform vec4 axis;
uniform vec3 pin;
uniform float age;
uniform sampler2D Lead,Fjords;
float hot(float q,float s){return exp(-s*abs(q));}
vec3 vault(vec2 p){
    vec3 ray=normalize(viewX*p.x+viewY*p.y+viewZ*.91);
    vec2 a=vec2(atan(ray.x,ray.z),asin(ray.y));
    vec3 gas=texture(Nebula,ping(rot(-.69)*a*vec2(.34,.69)+vec2(.55,.51))).rgb;
    vec3 sky=night*.56+gas*vec3(.64,.91,1.16);
    sky+=vec3(.025,.105,.346)*hot(length(a-pin.xy),2.79);
    vec2 q=rot(-axis.x)*p;
    vec3 rd=normalize(vec3(q,.91));
    float h=axis.y;
    float apparent=axis.z;
    float d0=asin(apparent)-atan(h/.91);
    float mu=dot(rd,vec3(0.,cos(d0),sin(d0)));
    float d=(mu-apparent)*inversesqrt(max(.004,1.-apparent*apparent));
    float foot=1.-apparent*apparent;
    float r=1./max(.0001,foot);
    float flight=apparent*apparent/(max(mu,apparent)+sqrt(max(0.,mu*mu-apparent*apparent)));
    vec2 surface=(vec2(rd.x,rd.z*cos(d0)-rd.y*sin(d0))*flight)*mix(7.,1.,ss(.04,.71,apparent));
    vec2 loc=rot(.56)*surface+vec2(.0072*pos.z,.0048*pos.x+axis.w);
    vec3 cloud=texture(Stratum,ping(loc*vec2(.66,1.39)+.33)).rgb;
    vec3 crystal=texture(Fjords,ping(rot(-.18)*loc*vec2(1.11,2.19)+.42)).rgb;
    vec3 foam=texture(Stratum,ping(rot(.3)*loc*vec2(1.93,3.82)+vec2(.61,.255))).rgb;
    vec3 base=mix(vec3(.005,.16,.48),crystal,ss(.17,.65,lum(crystal))*.87);
    float opacity=ss(.304,.841,lum(cloud)*.86+lum(foam)*.16);
    vec3 deep=mix(base,cloud,opacity);
    vec3 ink=billow(loc,loc*vec2(186.,92.),lum(deep)*1.13-.032);
    vec3 world=mix(deep,ink,.33+.33*pin.z);
    world=mix(world,vec3(.036,.222,.604),.62*ss(.64,.228,lum(deep)));
    float evening=ss(.54,.91,apparent);
    vec2 normal2=surface*inversesqrt(foot);
    vec3 normal=vec3(normal2,sqrt(max(.00001,1.-dot(normal2,normal2))));
    float solar=dot(normal,normalize(vec3(-.71,-.48,.52)));
    float limit=ss(-.4,.54,solar);
    float film=lum(texture(Fjords,ping(.53+rot(.59)*normal2*.53+vec2(.002*pos.z,.14))).rgb);
    float trace=lum(texture(Stratum,ping(.15+normal.xy*vec2(1.22,.89)+vec2(.61,axis.w))).rgb);
    float density=film*.67+trace*.53;
    vec3 live=palette(density,night,vec3(.023,.192,.682),vec3(.029,.824,.91),china);
    vec3 dusk=mix(night*.54,live*.62,density*.57);
    live=mix(dusk,live,limit);
    live=mix(live,vec3(.91,.96,1.),.74*ss(.69,.88,trace)*(.26+.74*limit));
    live+=vec3(.43,.066,.083)*ss(.144,.007,abs(solar+.16))*ss(.63,.86,density);
    world=mix(world,live,evening*.96);
    float dawn=hot(q.x-.23-.03*axis.w,4.7);
    float rift=hot(d,41.);
    float edge=hot(d,183.);
    world=mix(world,mix(ice,china,.71+.28*dawn),hot(d,14.+52.*evening)*.97);
    sky+=vec3(.024,.148,.54)*hot(d,11.);
    sky=mix(sky,vec3(.14,.77,.992),.78*rift);
    float warm=hot(d,17.)*dawn;
    vec3 c=mix(sky,world,ss(-.0011,.0011,d));
    c=mix(c,mix(china,vec3(1.,.6,.693),dawn),edge);
    c+=hot(d,380.)*vec3(.6,.71,.9)+warm*vec3(.93,.641,.347);
    return c;
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=vault(p);
    if(age<0.){
        vec2 q=vec2(.27,.178)+rot(-.064*age)*(p-vec2(.27,.178))*max(.035,1.-age*.103);
        vec4 pre=texture(Lead,q/sz+.5);
        float fall=ss(2.69,11.76,age-1.53*p.x+.96*p.y);
        c=mix(pre.rgb,c,fall);
    }
    pixel=vec4(c,1.);
}
