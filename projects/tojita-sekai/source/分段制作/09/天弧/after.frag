uniform sampler2D View;
vec3 chorus(vec3 c,vec2 p,float h){
    float t=f-10391.;
    float aa=0.,ink=0.;
    float k=0.;
    for(int i=0;i<8;++i){
        int glyphId=int[8](6,7,8,9,10,4,11,12)[i];
        vec2 r=vec2[8](vec2(-.637,.279),vec2(-.485,.276),vec2(-.401,.274),vec2(.171,.298),vec2(.304,.283),vec2(.407,.302),vec2(.543,.27),vec2(.696,.291))[i];
        float width=float[8](.223,.114,.089,.141,.171,.091,.218,.119)[i];
        float start=float[8](3.,15.,26.,44.,57.,77.,89.,115.)[i];
        float pos=ss(start-1.,start+5.,t);
        float key=ss(-.11,.06,pos*1.22-.64-(p.x-r.x+.27*(p.y-r.y))/width);
        key*=step(.0,t-start)*(i<3?ss(62.,55.,t+p.x*2.):ss(139.,133.,t+p.x*2.));
        aa+=key*glyph(p,glyphId,r,width);
        float contour=0.;
        if(key>0. && max(abs(p.x-r.x),abs(p.y-r.y))<.504*width){
            vec2 samplePos=r/sz+.5;
            float val=lum(textureLod(View,samplePos,log2(W/19.)).rgb);
            k=step(.511,val);

            for(int j=0;j<8;j++)
                contour=max(contour,glyph(p+.00375*rot(.785398*float(j))*vec2(1.,0.),glyphId,r,width));
        }
        ink+=key*contour;
    }
    float danger=mix(ss(.24,.61,h),ss(.65,.31,h),k);
    c=mix(c,mix(night,white,k),(.23+.68*danger)*min(1.,ink));
    return mix(c,mix(white,night,k),min(1.,aa));
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=textureLod(View,uv,0.).rgb;
    float h=lum(textureLod(View,uv,log2(W/35.)).rgb);
    vec4 L=texture(Lid,uv);
    float dark=ss(.43,.68,h)*ss(10391.,10402.,f);
    vec3 dye=mix(blue,night,.55+.37*sin(9.*p.y+11.*p.x));
    float bright=ss(.16,.69,lum(L.rgb)/max(L.a,.001));
    c=over(c,vec4(mix(L.rgb,L.a*dye,bright*dark),L.a));
    c=chorus(c,p,h);
    pixel=vec4(paper(c),1.);
}
