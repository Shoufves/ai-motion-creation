uniform sampler2D View;
float limb(vec2 p){
    vec3 ray=normalize(p.x*right+p.y*down+.91*gaze);
    vec3 v=vec3(0.,657.,-9.)-camera;
    float r=length(v);
    return (dot(v,ray)-sqrt((r-651.4)*(r+651.4)))/r;
}
vec3 words(vec3 c,vec2 p){
    float t=f-10110.;
    if(t<18.||t>134.)return c;
    float alpha=0.,under=0.;
    for(int i=0;i<6;i++){
        float start=float[6](19.,27.,41.,58.,83.,94.)[i];
        vec2 pos=vec2[6](vec2(-.739,-.382),vec2(-.674,-.382),vec2(-.702,-.27),vec2(-.556,-.263),vec2(-.426,-.242),vec2(-.325,-.244))[i];
        float w=float[6](.068,.068,.153,.16,.075,.125)[i];
        float h=ss(start-1.,start+4.,t);
        float mask=ss(-.04,.06,h-(p.y-pos.y+(p.x-pos.x)*.24)/w-.42);
        float r=mask*step(.001,h)*ss(131.,125.,t-4.*p.x);
        alpha+=glyph(p,i,pos,w)*r;
        under+=glyph(p-vec2(.0006,.002),i,pos,w)*r;
    }
    float luma=lum(textureLod(View,uv,log2(W/105.)).rgb);
    float a=ss(-.043,-.036,limb(p));
    float k=ss(10208.,10211.,f)*ss(10223.,10220.,f);
    a=mix(a,step(.477,luma),k);
    float top=ss(.089,.05,length(p-vec2(-.325,-.244)));
    a=mix(a,1.,top*ss(10210.,10212.,f)*ss(10220.,10218.,f));
    vec3 type=mix(white,night,a);
    c=mix(c,mix(night,white,a),(.78+.22*k)*min(1.,under));
    return mix(c,type,min(alpha,1.));
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=textureLod(View,uv,0.).rgb;
    vec4 eye=texture(Lid,uv);
    float e=ss(-.06,-.034,limb(p))*ss(1.01,2.28,s);
    vec4 base=texture(Lid,uv+vec2(0.,.0028));
    c=mix(c,mix(night,white,e),.49*base.a*ss(.39,1.8,s));
    float l=ss(.35,.88,lum(eye.rgb));
    vec3 back=mix(vec3(.025,.18,.53),night,.7+.29*sin(9.*p.y+11.*p.x));
    vec3 shade=mix(eye.rgb,back*eye.a,e*l);
    shade=mix(shade,mix(white,ice,l)*eye.a,.26*(1.-e)*(1.-l)*ss(.65,2.31,s));
    c=over(c,vec4(shade,eye.a));
    c=words(c,p);
    pixel=vec4(paper(c),1.);
}
