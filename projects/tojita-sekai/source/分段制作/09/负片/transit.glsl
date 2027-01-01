// A single travelling stencil. The moving incision replaces ink in place;
// it never picks up a second camera or runs a second scale curve.
vec4 letter(vec2 p,float time){
    float size=reach(time);
    float waist=aperture(time);
    float side=sign(p.x);
    vec2 q=p/size;
    float m=(abs(q.x)-waist)/(.875-waist);
    if(m<-.026||m>1.04)return vec4(0.);
    float u=clamp(m,0.,1.);
    float flex=ss(11018.32,11038.,time);
    float h=heightAt(u,flex);
    float y=q.y/h;
    if(abs(y)>1.06)return vec4(0.);
    float t=m+.089*flex*m*(1.-u);
    float fold=(time-11041.65)*.188-(1.-u)-.116*abs(y);
    float mask=ss(-.009,.001,t)*ss(1.009,.999,t);
    if(fold<0.){
        float x=side<0.?552.*(1.-t):610.+552.*t;
        x-=41.*flex*ss(1050.,1092.,x)*ss(99.,42.,132.+200.*y);
        vec2 at=(vec2(x,132.+y*200.)+vec2(90.,42.))/vec2(1280.,384.);
        vec4 k=textureGrad(English,at,dFdx(at),dFdy(at));
        float sw=ss(.06,.17,k.b/max(k.a,.01));
        float rim=stepcut(y+.44-u*.74+.018*(time-11031.),.009);
        vec3 face=mix(vec3(.999),vec3(.083,.164,.348)+.43*ss(.01,.88,u),sw);
        face=mix(face,white,max(rim*.9,ss(-.08,0.,fold)));
        return vec4(face,1.)*(k.a*mask);
    }
    float x=side<0.?mix(511.,4.,t):mix(489.,958.,t);
    // Normalise the black-body height of the Mincho capitals to the two
    // roman caps. The five characters still use the one advancing plane.
    float optical=ss(.29,.88,u);
    vec2 v=vec2(x,mix(151.,150.+side*7.5*u,u)+5.9*optical+
                y*(253.-21.*side*u)/(1.+.19*optical));
    vec3 color=vec3(0.);
    float alpha=0.;
    for(int i=0;i<5;i++){
        if((i<3)!=(side<0.))continue;
        float mid=float[5](112.,310.,439.,607.,829.)[i];
        vec4 k=block(v,i,mid);
        color=paint(color,k,mask,.9,.2);
        alpha+=k.a*mask*(1.-alpha);
    }
    return vec4(color,alpha);
}

vec4 exposeType(vec2 p){
    if(f<11008.)return vec4(0.);
    // The outer serifs travel many pixels during an exposure. A short
    // dense head, a longer preceding exposure. No filtered RGB copy.
    float dx=abs(p.x)/reach(f);
    float shutter=.32+.71*ss(.04,.86,dx)+.2*ss(11048.,11069.,f);
    shutter*=mix(.53,1.,ss(11011.,11027.,f));
    vec4 integrated=vec4(0.);
    float total=0.;
    const int taps=23;
    for(int i=0;i<taps;i++){
        float t=(float(i)+.5)/float(taps);
        float weight=.47+.99*ss(.05,.94,t)+1.79*ss(.62,.81,t)*ss(1.,.87,t);
        integrated+=letter(p,f+(t-.756)*shutter)*weight;
        total+=weight;
    }
    return integrated/total;
}
vec4 lastMark(vec2 p){
    if(f<11069.5)return vec4(0.);
    vec2 pos=p+vec2(.012,-.005);
    vec2 v=vec2(1059.,152.)+vec2(pos.x,pos.y+.21*pos.x*pos.x)*vec2(925.,465.)/.91;
    vec4 k=block(v,5,1020.);
    return vec4(paint(vec3(0.),k,1.,.91,stepcut(v.x-940.,9.)),k.a);
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=voidfield(p,vec3(p,1.));
    vec4 mark=exposeType(p);
    vec4 kana=lastMark(p);
    c=c*(1.-mark.a)+mark.rgb;
    pixel=vec4(c*(1.-kana.a)+kana.rgb,1.);
}
