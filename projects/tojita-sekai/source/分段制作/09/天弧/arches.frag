uniform sampler2D View,Lead,Soffit;
float rootAt(float x){
    float a=(1080.*x-18.)/752.;
    return (106.-203.*a*a-62.*a+25.*a*a*a)/1080.;
}
vec3 precede(vec3 c,vec2 p,float t){
    float accel=t+1.;
    float z=exp(-accel*(.034+.006*accel));
    vec2 focus=vec2(.116,.025);
    vec2 q=focus+rot(-accel*.034)*(p-focus)*z;
    vec3 old=texture(Lead,ping(.5+q/sz)).rgb;
    float edge=p.x+.56*p.y-1.17+ss(-2.,16.,t)*2.405;
    float cover=ss(.13,-.073,edge);
    float strike=ss(.027,.0,abs(edge));
    c=mix(c,old,cover)+vec3(.318,.44,.56)*strike;

    // Map the seam onto the existing eyelash. The vanishing ray passes through the central arch.
    float walk=ss(1.,16.,t);
    vec2 center=vec2(.011,.257);
    vec2 v0=p-mix(center,vec2(-.012,.006),walk);
    vec2 v=center+rot(-.45*walk)*v0*mix(1.,.011,walk)/(1.+walk*.44*p.x);
    vec4 a=plate(Lid,v/sz+.5);
    float ink=lum(textureLod(Lead,ping(.5+q/sz),log2(W/35.)).rgb);
    float clear=lum(textureLod(View,uv,log2(W/35.)).rgb);
    float op=ss(.43,.68,mix(ink,clear,1.-cover));
    vec3 rev=mix(blue,night,.55+.37*sin(9.*v.y+11.*v.x));
    vec3 color=mix(a.rgb,a.a*rev,ss(.16,.69,lum(a.rgb)/max(.001,a.a))*op);
    float dy=v.y-rootAt(v.x);
    vec2 st=vec2(.493+v.x*.73,dy*1.83+.028+.069*(1.-walk));
    vec4 ribs=plate(Soffit,st);
    float flank=ss(.696,.568,abs(v.x));
    float reveal=ss(-.031,.116,.066*t-dy-.58*abs(v.x+.084));
    ribs*=flank*reveal*ss(.68,.27,st.y)*ss(0.,.042,st.y);
    vec3 tint=palette(lum(ribs.rgb)/max(.01,ribs.a),night,lapis,jade,china);
    ribs.rgb=mix(ribs.rgb,ribs.a*tint,.87-.72*walk);
    c=over(c,ribs);
    return over(c,vec4(color,a.a));
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=textureLod(View,uv,0.).rgb;
    float t=f-10531.;
    if(t<16.){
        vec3 sum=vec3(0.);
        for(int j=0;j<12;++j)sum+=precede(c,p,t+.395*(float(j)/11.-.5));
        c=sum/12.;
    }
    pixel=vec4(paper(c),1.);
}
