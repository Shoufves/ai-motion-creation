uniform sampler2D cutType;
vec3 fracture(vec3 c,vec2 p){
    if(f<9829.||f>=9899.)return c;
    vec2 lens=turn(-.116)*(p-vec2(954.,520.))/vec2(518.,326.);
    float shadow=exp(-pow(dot(lens,lens),2.)*.68);
    vec3 page=mix(c,ink,.78*shadow);
    vec2 g=(p-vec2(499.,264.))/vec2(928.,464.);
    vec4 plate=sampleCut(cutType,g);
    if(plate.r>.001){
        vec3 pigment=plate.gba/plate.r;
        float when=9828.+pigment.x*(255./12.);
        float written=sm(-.15,.31,f-when);
        vec3 inked=mix(paper,cyan,pigment.z*.79);
        inked=mix(inked,rose,pigment.y*.91);
        inked=mix(inked,vec3(.66,.97,1.),.65*(1.-sm(.05,.65,f-when)));
        page=mix(page,inked,plate.r*written);
    }
    return mix(c,page,1.-S(9889.,9899.));
}
