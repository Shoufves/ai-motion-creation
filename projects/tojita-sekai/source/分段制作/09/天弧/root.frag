uniform sampler2D View;
uniform vec3 loc,bx,by,bz;
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=textureLod(View,uv,0.).rgb;
    vec3 ray=p.x*bx+p.y*by+.91*bz;
    float z=7.82;
    if(loc.z<z){
        vec2 land=(loc.xy+ray.xy*(z-loc.z)/ray.z)*(.91/z);
        vec4 art=plate(Lid,.5+land/sz);
        vec3 dye=mix(blue,night,.55+.37*sin(9.*land.y+11.*land.x));
        float bright=ss(.16,.69,lum(art.rgb)/max(art.a,.001));
        float dark=ss(.43,.68,lum(textureLod(View,uv,log2(W/35.)).rgb));
        c=over(c,vec4(mix(art.rgb,dye*art.a,bright*dark),art.a));
    }
    pixel=vec4(paper(c),1.);
}
