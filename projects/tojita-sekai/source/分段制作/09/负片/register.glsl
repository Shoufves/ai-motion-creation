vec3 entrance(vec3 c,vec2 p){
    // 0.48 frame width at 11017. The lens does not bend the shoulders until
    // both complete words are already formed and have crossed half-frame.
    float x0=clamp((f-11008.)/10.,0.,1.);
    float initial=.083+.436*(.66*x0+.34*x0*x0);
    float open=ss(11018.,11038.,f);
    float press=ss(11018.,11024.,f);
    float approach=ss(11024.,11040.,f);
    float jp=ss(11040.,11050.,f);
    float lift=ss(11048.,11072.,f);
    float arrive=ss(11069.6,11077.2,f);
    float force=max(.0,f-11078.8);
    float depart=.0131*force*force*force;
    float size=initial+.179*press+.261*approach-.086*jp+.081*lift+depart;
    float edge=.875+.009*lift;
    float throat=.064+.092*jp+.019*lift+.191*arrive;
    vec2 q=p/size;
    // Two wings pass the camera before the far-side stroke can cut across them.
    q.x-=sign(p.x)*(.122*ss(11078.,11082.2,f)+.45*ss(11082.,11084.2,f));
    float side=sign(q.x);
    float m=(q.x*sign(p.x)-throat)/(edge-throat);
    float u=clamp(m,0.,1.);
    float convex=.552*sq(u)+.101*u+.176+.083*pow(u,6.);
    float h=mix(mix(.294,convex,open),.218+.141*u+.445*sq(u)+.08*lift,jp);
    float y=q.y/h;
    float t=m+.092*open*m*(1.-u);
    float stroke=.89*(1.-u)+.22*abs(y);
    float cutover=ss(-.15,.08,jp*1.32-stroke-.153);
    if(m>-.075&&m<1.19&&abs(y)<1.17){
        if(cutover<1.){
            float x=side<0.?552.*(1.-t):610.+552.*t;
            // The right i starts with a centered lozenge, then extends to the apex.
            float shift=ss(1050.,1092.,x)*ss(99.,42.,132.+200.*y);
            x-=41.*open*shift;
            vec2 at=(vec2(x,132.+y*200.)+vec2(90.,42.))/vec2(1280.,384.);
            vec4 k=texture(English,at);
            float sw=ss(.06,.17,k.b/max(k.a,.01));
            float gl=stepcut(y+.44-u*.74+.018*(f-11031.),.009);
            vec3 face=mix(vec3(.999),vec3(.083,.164,.348)+.43*ss(.01,.88,u),sw);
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
