// Both words share one physical bounding curve. The light slit is held clear
// through the final vowel of sekai, including the leading temporal sample.
vec3 entrance(vec3 c,vec2 p){
    float jp=ss(11040.,11050.,f);
    float onset=ss(11007.,11023.,f);
    float readable=ss(11016.,11040.,f);
    float lift=ss(11048.,11072.,f);
    float arrive=ss(11069.6,11077.2,f);
    float force=max(.0,f-11078.8);
    float depart=.0131*force*force*force;
    float size=.035+.732*onset+.192*readable-.086*jp+.081*lift+depart;
    float edge=.875+.009*lift;
    float throat=.068+.088*jp+.02*lift+.191*arrive;
    vec2 q=p/size;
    float side=sign(q.x);
    float m=(abs(q.x)-throat)/(edge-throat);
    float u=clamp(m,0.,1.);
    float convex=.538*sq(u)+.071*u+.139;
    convex+=.117*pow(u,6.);
    float h=mix(convex,.218+.141*u+.445*sq(u)+.08*lift,jp);
    float y=q.y/h;
    float t=m+.092*m*(1.-u);
    float stroke=.89*(1.-u)+.22*abs(y);
    float cutover=ss(-.15,.08,jp*1.32-stroke-.153);
    if(m>-.075&&m<1.19&&abs(y)<1.17){
        if(cutover<1.){
            float x=side<0.?552.*(1.-t):610.+552.*t;
            vec2 at=(vec2(x,154.+y*244.)+vec2(90.,42.))/vec2(1280.,384.);
            vec4 k=texture(English,at);
            float n=k.b/max(.01,k.a);
            float sw=ss(.06,.17,n);
            float gl=stepcut(y+.44-u*.74+.018*(f-11031.),.008);
            vec3 face=mix(vec3(.996),vec3(.058,.124,.298)+.51*ss(.01,.88,u),sw);
            face=mix(face,vec3(1.),gl*.9);
            c=mix(c,face,k.a*(1.-cutover)*ss(-.016,.001,t)*ss(1.018,.998,t));
        }
        if(cutover>.0){
            float x=side<0.?mix(511.,4.,t):mix(489.,958.,t);
            vec2 v=vec2(x,mix(151.,150.+side*7.5*u,u)+y*(253.-21.*side*u));
            for(int i=0;i<5;i++){
                if((i<3)!=(side<0.))continue;
                float mid=float[5](112.,310.,439.,607.,829.)[i];
                vec4 k=block(v,i,mid);
                c=paint(c,k,cutover*ss(-.032,.016,t),.86,.2);
            }
        }
    }
    if(f>=11069.5){
        float dt=f-11070.;
        float rush=.00295*pow(max(.0,dt-8.2),4.);
        float span=.91+.51*ss(-.36,4.1,dt)+.83*ss(3.,11.,dt);
        float push=1.+rush;
        vec2 pos=(p+vec2(.012,-.005))/push;
        vec2 v=vec2(1059.,152.)+vec2(pos.x,pos.y+.21*pos.x*pos.x)*vec2(925.,465.)/span;
        vec4 k=block(v,5,1020.);
        float beam=stepcut(v.x-940.-248.*fract((f-11070.)*.14),9.);
        c=paint(c,k,1.,.91,beam);
    }
    return c;
}
