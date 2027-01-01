uniform sampler2D View;
uniform int station;
void main(){
    vec3 c=textureLod(View,uv,0.).rgb;
    float h=lum(textureLod(View,uv,log2(W/29.)).rgb);
    vec4 L=texture(Lid,uv);
    // Preserve every pixel of the same engraved silhouette, including the two high strokes.
    float dark=ss(.515,.72,h);
    if(station==0)dark=.92+.08*dark;
    if(station==4)dark=.93+.07*dark;
    if(station==5)dark=max(dark,.87*(1.-ss(10348.,10352.,f)));
    if(station==7)dark*=1.-ss(10377.,10388.,f);
    vec3 blueback=mix(vec3(.055,.257,.61),night,.36+.28*sin(13.*uv.x-4.*uv.y));
    vec3 col=mix(L.rgb,blueback*L.a,dark*ss(.18,.83,lum(L.rgb)/max(.01,L.a)));
    c=over(c,vec4(col,L.a));
    pixel=vec4(clamp(c,0.,1.),1.);
}
