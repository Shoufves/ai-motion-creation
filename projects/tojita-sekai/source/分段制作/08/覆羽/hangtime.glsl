// At ma preserve the incoming image and velocity; vertical momentum
// continues for the whole vowel while the lens settles toward infinity.
float coast(float nearLayer){
    float b=sat((f-10085.)/24.);
    float lift=b*(1.-.5*b);
    float radial=(1.-pow(1.-b,12.))/12.;
    return (69.+24.*1.58*mix(radial,lift,nearLayer))/(69.+4.*1.58);
}
float apex(){
    float t=clamp((f-10016.)/69.,0.,1.);
    if(f<=10085.)return 69.*(.42*t+.58*t*t)/(69.+4.*1.58);
    return coast(.16);
}
vec2 projectPage(vec2 p,float depth){
    float lead=S(9973.,10016.);
    float rise=1.-apex();
    float climb=rise;
    if(f>10085.){
        rise=1.-coast(.16+.19*smoothstep(1.,1.82,depth));
        climb=1.-coast(1.);
    }
    vec2 axis=vec2(989.,533.);
    float retreat=pow(depth,.96);
    float plane=1.+lead*(-.109*depth+.505*retreat*rise);
    vec2 pitch=vec2(-62.,107.)*retreat*climb+vec2(0.,37.)*depth;
    return axis+(p-axis+pitch*lead)*plane;
}
