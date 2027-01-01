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
    float alpha=0.,under=0.,dark=0.,key=0.;
    for(int i=0;i<6;i++){
        float start=float[6](19.,27.,41.,58.,83.,94.)[i];
        vec2 pos=vec2[6](vec2(-.739,-.382),vec2(-.674,-.382),vec2(-.702,-.27),vec2(-.556,-.263),vec2(-.426,-.242),vec2(-.325,-.244))[i];
        float w=float[6](.068,.068,.153,.16,.075,.125)[i];
        if(length(p-pos)>.79*w)continue;
        float h=ss(start-1.,start+4.,t);
        float mask=ss(-.04,.06,h-(p.y-pos.y+(p.x-pos.x)*.24)/w-.42);
        float r=mask*step(.001,h)*ss(131.,125.,t-4.*p.x);
        float ink=glyph(p,i,pos,w)*r;
        if(ink>alpha)alpha=ink;
        if(max(abs(p.x-pos.x),abs(p.y-pos.y))<.52*w){
            vec2 xy=.5+pos/sz;
            float light=lum(textureLod(View,xy,log2(W/19.)).rgb);
            dark=step(.521,light);
            for(int j=0;j<8;j++)
                under=max(under,r*glyph(p+.0036*rot(float(j)*.785398)*vec2(1.,0.),i,pos,w));
        }
    }
    float light=lum(textureLod(View,uv,log2(W/108.)).rgb);
    float against=mix(ss(.24,.56,light),ss(.67,.38,light),dark);
    c=mix(c,mix(night,white,dark),(.17+.76*against)*under);
    return mix(c,mix(white,night,dark),alpha);
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=textureLod(View,uv,0.).rgb;
    vec4 eye=texture(Lid,uv);
    float e=ss(.427,.704,lum(textureLod(View,uv,log2(W/39.)).rgb))*ss(.54,1.43,s);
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
