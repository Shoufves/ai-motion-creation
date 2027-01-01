uniform sampler2D View,Lead;
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=textureLod(View,uv,0.).rgb;
    float t=f-10531.;
    if(t<15.){
        float accel=t+1.;
        float z=exp(-accel*(.042+.007*accel));
        vec2 focus=vec2(.116,.025);
        vec2 q=focus+rot(-accel*.034)*(p-focus)*z;
        vec3 old=texture(Lead,ping(.5+q/sz)).rgb;
        float cover=ss(.86,.57,p.x+.56*p.y-.4+ss(-2.,16.,t)*2.11);
        float strike=ss(.027,.0,abs(p.x+.56*p.y-1.18+ss(-2.,16.,t)*2.11));
        c=mix(c,old,cover)+vec3(.318,.44,.56)*strike;
    }
    vec4 l=texture(Lid,uv);
    float h=lum(textureLod(View,uv,log2(W/39.)).rgb);
    float d=ss(.43,.68,h);
    vec3 color=mix(l.rgb,l.a*night,ss(.16,.69,lum(l.rgb)/max(l.a,.001))*d);
    float notch=ss(13.,10.,t+3.5*p.x-1.3*p.y);
    c=over(c,vec4(color,l.a)*notch);
    pixel=vec4(paper(c),1.);
}
