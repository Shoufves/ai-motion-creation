// A reflection vanishing at the horizon, not a constant white cross.
// Light from the last lock exposes the cyan coast, then dies into the slit.
vec3 corona(vec2 p,float t,float fleck){
    if(t<8260. || t>=8289.)return vec3(0.);
    vec2 q=p-vec2(.071,-.032);
    float age=t-8260.;
    float burst=exp(-.355*age);
    float ember=exp(-.160*age)*(1.-smoothstep(17.,24.,age));
    float iris=exp(-.65*age);
    float r=length(q);
    float x=q.x*.97968-q.y*.20063;
    float y=q.y*.97968+q.x*.20063;
    vec3 indigo=vec3(.115,.31,.96);
    vec3 cyan=vec3(.175,.748,1.);
    vec3 hot=vec3(1.,.925,.822);
    vec3 snow=vec3(.89,.985,1.);
    float light=clamp(.85+.56*fleck,.8,1.4);
    // The clipped core decays faster than scattered light on the lake.
    vec3 c=(indigo*.72+cyan*.34)*burst*exp(-r*7.5)*light;
    c+=cyan*ember*2.25*exp(-r*28.);
    c+=hot*exp(-r*r*610.)*burst*1.8;
    c+=snow*exp(-r*r*2850.)*ember*2.6;
    c+=hot*exp(-r*r*29300.)*ember*3.1;
    c+=indigo*.3*exp(-r*4.)*iris;
    // The two grazes have different anisotropy; the lower image is broken
    // by microstructure travelling with the reflected water.
    float rail=exp(-abs(x)*3.88);
    float disc=max(.003,.031*iris+.0063*ember);
    c+=cyan*1.69*rail*burst*exp(-abs(y)/disc)*light;
    c+=snow*1.24*exp(-abs(x)*3.4-abs(y)*385.)*ember;
    c+=vec3(.94,.407,.49)*.71*exp(-abs(y-.0053)*420.-abs(x+.024)*6.)*burst;
    c+=cyan*.83*exp(-abs(y+.0061)*770.-abs(x-.07)*7.)*burst;
    for(int j=0;j<4;++j){
        float angle=(j==0?1.565:j==1?.727:j==2?2.214:1.512);
        vec2 v=vec2(cos(angle),sin(angle));
        vec2 a=vec2(x,y);
        float u=dot(a,v), d=dot(a,vec2(-v.y,v.x));
        float spread=(j==0?.21:j==1?.091:j==2?.123:.044);
        float scale=abs(u)/spread;
        float width=.00043+.00262*exp(-8.*scale)+.002*iris;
        float spike=exp(-1.75*scale);
        float split=.0021*u/spread;
        vec3 col=u<0.?vec3(.95,.585,.76):vec3(.413,.945,1.);
        c+=spike*(snow*exp(-abs(d)/width)*1.53+col*exp(-abs(d-split)*.64/width))*(.61*ember+.74*burst);
        c+=spike*.29*light*cyan*exp(-abs(d)/(.0028+.017*iris))*burst;
    }
    return c;
}
