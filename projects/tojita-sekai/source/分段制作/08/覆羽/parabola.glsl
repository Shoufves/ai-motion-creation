// Separate projection depths for contact, the shore and the two near banks.
// Integrate the launch, then an eleven-frame brake with a matching first derivative.
float apex(){
    float t=clamp((f-10016.)/69.,0.,1.);
    float b=sat((f-10085.)/12.);
    return (69.*(.42*t+.58*t*t)+4.*1.58*(1.-pow(1.-b,3.)))/(69.+4.*1.58);
}
vec2 projectPage(vec2 p,float depth){
    float lead=S(9973.,10016.);
    float rise=1.-apex();
    vec2 axis=vec2(989.,533.);
    float retreat=pow(depth,.96);
    float plane=1.+lead*(-.109*depth+.505*retreat*rise);
    vec2 pitch=vec2(-62.,107.)*retreat*rise+vec2(0.,37.)*depth;
    return axis+(p-axis+pitch*lead)*plane;
}
