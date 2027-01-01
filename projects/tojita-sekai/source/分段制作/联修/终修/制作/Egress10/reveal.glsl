// Same hinged petals and erosion as the print. Sample the space left behind.
void main(){
    vec2 p=gl_FragCoord.xy*2./W-vec2(1.,.5625);
    float cover=bloom(p,(f-11936.)*.005).a;
    col=vec4(vec3(1.-cover),1.);
}
