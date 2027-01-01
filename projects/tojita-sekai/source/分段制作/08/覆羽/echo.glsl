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
    // The earlier stroke gives up its white ink to the next line at the left.
    float trail=sm(.0,.37,(f-9868.)*.34+.00130*(p.x-934.)+.00031*(p.y-542.)-.045);
    vec3 field=mix(page,c,trail);
    if(f>=9870.){
        vec2 at=vec2(203.,412.);
        vec2 focus=(p-at)/vec2(320.,283.);
        float ground=1.-sm(.42,1.24,length(focus)-.09*texture(tide,p/frame).r);
        field=mix(field,ink,.77*ground*S(9869.,9872.));
        float start=sm(.0,1.,.68*(f-9870.)+.39-(p.y-at.y)/340.-(p.x-at.x)/646.);
        vec3 tone=mix(paper,cyan,.58*S(9884.,9886.)*(1.-S(9888.,9891.))*edge(p.y+.37*p.x-280.-87.*(f-9885.),22.));
        field=mix(field,tone,start*letter(p,17,at,359.,0.));
    }
    return field;
}

// Lift
vec3 liftword(vec3 c,vec2 p){
    vec3 field=c;
    float split=S(9966.,9977.);
    float x=203.+164.*ease(9900.,9920.)+111.*split;
    float y=412.-39.*split;
    vec2 block=(p-vec2(x-19.,y+47.))/vec2(324.,439.);
    float spot=1.-sm(.49,1.22,length(block)-.16*texture(snow,p/frame).r);
    vec2 bottom=(p-vec2(x+162.,y+325.))/vec2(157.,113.);
    spot=max(spot,S(9930.,9936.)*(1.-sm(.50,1.08,length(bottom)-.12*texture(tide,p/frame).r)));
    float anchor=sm(-.32,.05,block.x)*sm(-.41,.1,block.y);
    field=mix(field,milk,.965*spot);
    field=addword(field,p,17,vec2(x,y),359.,9896.,ink);
    field=addword(field,p,18,vec2(x-89.,y+211.),134.,9903.6,ink);
    field=addword(field,p,19,vec2(x+42.,y+219.),134.,9911.6,ink);
    field=addword(field,p,20,vec2(x+155.,y+213.),86.,9923.6,ink);
    field=addword(field,p,21,vec2(x-85.,y+348.),144.,9934.6,ink);
    field=addword(field,p,22,vec2(x+52.,y+355.),130.,9946.6,ink);
    field=addword(field,p,23,vec2(x+186.,y+347.),129.,9960.,ink);
    return mix(c,field,1.-S(10013.,10020.));
}
