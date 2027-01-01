// The combs have pulled a sheet of sky out from between the shuttle's jaws.
// On the back of it there are three reliefs: the shore, the bloom, the town.
vec3 relief(vec2 p,int i,float r){
    vec2 uv=vec2(.5,.52)+vec2(.47,-.55)*p;
    float image=cloud(uv);
    float ground=stone(uv);
    vec3 col=print3(.21+.51*image+.31*ground,lead,china,white);
    if(i==0){
        float water=sea(uv);
        col=print3(.11+.83*water,ink,cobalt,white);
        col=mix(col,mint,stroke(uv.y-.564,.015));
    }
    if(i==1){
        vec4 petal=texture(bough,flip((uv-.47)*.84+.5));
        col=print3(.18+.63*image,ink,lead,cobalt);
        col=mix(col,print3(.05+.97*petal.r,ink,mint,vellum),petal.a);
    }
    if(i==2){
        vec4 city=texture(town,flip(uv));
        col=print3(.37+.64*image,china,ice,white);
        col=mix(col,print3(city.r,ink,lead,ice),city.a);
    }
    return mix(col,white,.34*smoothstep(.72,.94,r));
}

// The press shares a rigid crosshead. Its moving plates only slide inside
// the guides. The three landmarks transfer onto the surface beneath each die.
vec3 platen(vec3 base,vec2 v,int i,float head,float roller,float impulse){
    float x=v.x;
    float y=v.y-head;
    float ax=abs(x);
    float surface=texture(slope,flip(vec2(.53+x*.61,.85-y*.76))).r;
    float stone0=stone(vec2(x*.39+.17,.77-y*.49));
    float grain0=dust(vec2(x*.58,y*.69));
    float metal=texture(kiln,flip(vec2(.37+.39*x,.57-.38*y))).r;
    vec3 face=print3(.16+.31*metal+.29*surface+.18*grain0,ink,lead,china);
    vec3 edge=print3(.19+.39*metal+.29*stone0,lead,china,vellum);
    vec3 col=base;
    // Dark bevel, inset enamel face and the relief etched into it.
    float bevel=.73+.061*smoothstep(.26,.57,y)-.19*smoothstep(.79,1.13,y);
    float fillet=ax-bevel;
    float foot=y-.04-.041*sq(x);
    float face0=max(fillet,-foot);
    vec2 plate=vec2(x*1.41,(y-.48)*2.97);
    vec3 emblem=relief(plate,i,.0);
    float luma=dot(emblem,vec3(.21,.72,.07));
    face=mix(face,print3(.89-.78*luma,ink,cobalt,ice),smoothSign(.66-ax)*stroke(y-.48,.28));
    face=mix(face,lead,smoothSign(x-.59));
    face=mix(face,edge,smoothSign(-x-.64));
    face=mix(face,ice,stroke(fillet+.057,.013));
    face=mix(face,mint,stroke(foot-.127,.022));
    face=mix(face,vellum,stroke(foot-.094,.008));
    face=mix(face,ink,stroke(foot-.062,.021));
    float steps=fract((x+.69)*11.3);
    face=mix(face,white,stroke(steps-.36,.097)*stroke(foot-.041,.037));
    face=mix(face,ink,stroke(y-.817,.059));
    face=mix(face,white,stroke(y-.847,.014));
    float recess=abs(fract(x*5.)-.5)-.24;
    face=mix(face,ink,smoothSign(-recess)*smoothSign(y-.91));
    col=mix(col,ink,smoothSign(.034-face0));
    col=mix(col,face,smoothSign(-face0));
    // Cylinder contact. These teeth remain attached to the moving platen.
    float tooth=fract(x*10.+roller*.31);
    float teeth=stroke(tooth-.47,.43-.61*max(.0,-foot));
    float contact=stroke(foot+.017,.067)*smoothSign(.71-ax)*teeth;
    vec3 cast0=glaze((tooth-.47)*2.5,.24,china);
    col=mix(col,cast0,contact);
    col=mix(col,ice,stroke(foot+.071,.011)*contact);
    float glow=exp(-.91*sq(x)-23.*abs(foot));
    col+=vec3(.39,.53,.77)*glow*impulse;
    return col;
}

vec3 impression(){
    float a=mark(32.),b=mark(33.),c=mark(34.),d=mark(35.);
    float e=mark(36.),g=mark(37.),h=mark(38.),k=mark(39.);
    float t=phase(8565.,8635.);
    float roll=ease(8598.,8634.);
    float approach=drive(8635.,7.);
    float flow=.26*a+.31*b+.36*c+.31*d+.27*e+.34*g+.41*h+.43*k+.84*t;
    float rot0=.18-.17*a-.13*b+.16*c+.11*d-.33*e+.36*g+.24*h-.19*k;
    vec2 anchor=vec2(.27+.46*a-.59*b-.63*c+.51*d+.49*e-.37*g-.36*h+.29*k,
                     -.26+.24*a+.09*b+.13*c+.19*d+.23*e-.29*g-.39*h+.16*k);
    float zoom=.73-.16*a+.063*b+.069*c-.17*d+.13*e+.19*g+.24*h+.28*k+.48*approach;
    vec2 q=rot(pos-anchor,rot0)/zoom;
    float x=q.x;
    float lift=.91*e+.97*g+.91*h+.93*k;
    float curvature=.079*sq(x)-.19*roll*sq(x);
    float arch=q.y-curvature;
    float shift=.33*e+.69*g+.53*h+.28*k;
    float wave=.13*sin(1.87*x-.49*flow)+.39*sin(1.17*x+.43*flow);
    float seam=arch-roll*wave;
    vec2 sky0=vec2(.47+.21*q.x-.091*flow,.77-.26*q.y);
    float rough=dust(vec2(.29*q.x,.71*seam));
    float g0=cloud(sky0);
    float c0=cotton(sky0);
    float stone0=stone(sky0);
    vec3 col=print3(.17+.42*g0+.37*c0+.14*rough,lead,china,vellum);
    // The top beam is stationary until all three impressions have been made.
    float frame=arch-1.27-lift;
    float strut=fract((x+.98)/1.96);
    float edge=abs(strut-.5)-.42;
    vec3 beam=print3(.14+.46*stone0+.21*g0+.16*rough,ink,lead,ice);
    beam=mix(beam,mint,stroke(edge-.023,.009));
    beam=mix(beam,white,stroke(edge-.044,.006));
    beam=mix(beam,ink,stroke(frame-.14,.068));
    beam=mix(beam,white,stroke(frame-.16,.019));
    float post=smoothSign(edge)*smoothSign(frame+1.11);
    col=mix(col,beam,max(smoothSign(frame),post));
    vec2 stage0=vec2(x+shift,seam);
    float rollUp=1.21*e+1.19*g+1.36*h+1.07*k;
    float height=abs(seam+.77)-.79;
    float crest=seam+rollUp*.29-.16*stage0.x+.61*k+.31*approach;
    vec3 wet=print3(.31+.52*g0+.37*c0,china,ice,vellum);
    float paper=height-.069*rough-.14*roll*wave;
    float gate=smoothSign(-paper);
    col=mix(col,wet,gate);
    for(int i=0;i<3;i++){
        float j=float(i);
        float knock=beat(33.+j);
        float down=drive(knock,6.);
        float up=hit(knock+1.,6.);
        float pulse=hit(knock-.9,1.73)*(1.-hit(knock+2.,4.));
        float spread=hit(knock-.51,6.);
        float z=(j-1.)*1.96;
        float y0=.87*(1.-down)+.72*up+lift-.047*pulse;
        vec2 die=vec2(x-z,arch);
        col=platen(col,die,i,y0,flow,pulse);
        vec2 p=vec2(stage0.x-z+.086*roll*sq(seam),seam);
        float w=abs(p.x)+.066*p.y-.11*roll*wave;
        float reg=.91-w+.13*rough;
        float flood=p.y+1.89*spread+.047*rough-.24*sq(p.x);
        float inked=smoothSign(reg)*smoothSign(flood)*gate*spread;
        vec2 uv=vec2(p.x*1.09,(p.y+.79)*1.26);
        vec3 image=relief(uv,i,.0);
        float print0=dot(image,vec3(.24,.67,.09));
        image=mix(image,print3(print0,ink,cobalt,vellum),.29);
        vec3 negative=print3(1.-print0,ink,china,white);
        vec2 overleaf=vec2(.51+.24*uv.x-.073*flow,.51-.31*uv.y+.12*roll);
        negative=mix(negative,coast(overleaf,false),.76*k);
        float turn=crest-.53+.31*wave;
        image=mix(image,negative,smoothSign(turn));
        image=mix(image,white,stroke(turn,.042));
        image=mix(image,mint,stroke(turn+.069,.014));
        col=mix(col,image,inked);
        col=mix(col,ice,stroke(flood,.039)*spread*smoothSign(reg)*gate);
        float wash=exp(-1.46*sq(p.x)-14.*abs(p.y));
        col+=vec3(.44,.69,.84)*wash*pulse;
        float halo=length(vec2(p.x*.81,p.y*2.06))-.16-1.24*up+.039*rough;
        col=mix(col,vellum,stroke(halo,.039)*down*(1.-up));
    }
    float fringe=paper-.021*rough;
    col=mix(col,lead,stroke(fringe,.042)*gate);
    col=mix(col,mint,stroke(fringe+.043,.011)*gate);
    col=mix(col,vellum,stroke(fringe+.074,.009)*gate);
    float lift0=seam-.036*rough;
    vec3 reverse0=print3(.17+.48*stone0+.38*g0,ink,lead,china);
    float belly=lift0-.09*e-.41*g-.61*h-.71*k;
    float hem=smoothSign(lift0)*smoothSign(-belly)*e;
    col=mix(col,reverse0,hem);
    col=mix(col,ice,stroke(belly,.023)*e);
    return col;
}

vec3 unpeel(){
    float a=mark(40.),b=mark(41.),c=mark(42.),d=mark(43.);
    float t=phase(8635.,8670.);
    float flow=.41*a+.39*b+.48*c+.67*d+1.04*t;
    float angle=-.46+.27*a-.41*b+.39*c+.41*d;
    vec2 eye=vec2(.59-.33*a-.68*b+.37*c+.28*d,.13-.34*a+.42*b+.19*c-.43*d);
    vec2 v=rot(pos-eye,angle);
    vec2 p=v/(.89-.12*a+.31*b+.29*c+.16*d+.51*drive(8670.,6.));
    float river=p.y+.071*p.x+.091*sq(p.x);
    vec2 uv=vec2(.51+.18*p.x-.21*flow,.54-.39*river);
    float sea0=sea(uv);
    float cotton0=cotton(uv);
    vec3 col=print3(.12+.51*sea0+.34*cotton0,ink,lead,ice);
    vec2 centre=vec2(.39+.21*p.x-.091*flow,.63-.41*river);
    vec3 underside=coast(centre,false);
    col=mix(col,underside,smoothSign(river));
    // Each score line is a physical crease. Its reverse face is exposed as
    // the flap pivots past vertical, so time and colour invert together.
    for(int i=8;i>=0;i--){
        float j=float(i);
        float peel=ease(8633.+2.4*j,8647.+2.4*j);
        float axis=-2.47+.58*j-.12*flow;
        float hinge=PI*(1.-peel)+.12;
        float width=.59*cos(hinge);
        float height=.28*sin(hinge);
        float x=p.x-axis+.094*river;
        float u=x/(width+.0001);
        float y=river-u*height;
        float rough=dust(vec2(.41*x,.32*y));
        float curl=.71+.43*abs(axis)-.052*rough+.24*sin(j*1.46);
        float edge0=abs(y)-curl;
        float flap=smoothSign(u)*smoothSign(1.-u)*smoothSign(-edge0);
        vec2 sample0=vec2(.51+.17*(axis+.58*u)-.091*flow,.64-.48*y);
        vec3 print0=coast(sample0,false);
        float ink0=stone(sample0);
        vec4 street0=texture(town,flip(vec2(sample0.x*.77,.99-.72*abs(y))));
        float sky0=cloud(sample0);
        vec3 back=print3(.19+.47*ink0+.36*sky0,ink,china,white);
        vec3 town0=print3(.96-.84*street0.r,ink,cobalt,vellum);
        back=mix(back,town0,street0.a);
        vec3 face=width>.0?back:print0;
        face=mix(face,ink,stroke(u-.976,.029)*.86);
        face=mix(face,ice,stroke(u-.92,.017));
        face=mix(face,mint,stroke(y,.013));
        face=mix(face,white,stroke(edge0+.073,.029));
        face=mix(face,ink,stroke(edge0+.026,.021));
        col=mix(col,face,flap);
    }
    float crease=river-.043*sq(p.x)+.064*cos(p.x*3.1);
    float band=.014+.017*a+.024*c+.059*d;
    col=mix(col,ink,stroke(crease,band+.021));
    col=mix(col,print3(.12+.51*sea0+.41*cotton0,lead,china,white),stroke(crease,band));
    col=mix(col,vellum,stroke(crease-.31*band,.014));
    col=mix(col,mint,stroke(crease+.71*band,.01));
    return col;
}

vec3 release(){
    float a=mark(44.),b=mark(45.),c=mark(46.),d=mark(47.);
    float t=phase(8670.,8705.);
    float flow=.33*a+.62*b+.31*c+.46*d+.81*t;
    float drive0=drive(8705.,9.);
    float spin=.32+.36*a-.28*b+.19*c+.19*d;
    vec2 pivot=vec2(.27-.39*a-.48*b+.38*c+.17*d,-.23+.16*a-.23*b+.31*c+.24*d);
    vec2 q=rot(pos-pivot,spin);
    float x=q.x;
    float z=sign(q.y);
    float track=q.y-.091*sq(x)+.121*sin(.73*x);
    float y=abs(track);
    float grit=dust(vec2(.34*x-.11*flow,.51*y));
    float shaft=.083+.041*a+.17*b+.19*c+.33*d+.63*drive0;
    float rim0=y-(.21+.28*abs(x)+.17*sq(x))*shaft-.031*grit;
    float g=cloud(vec2(.31+.18*x-.063*flow,.67-.47*q.y));
    float ink0=stone(vec2(.47+.29*x-.13*flow,.74-.38*rim0));
    vec3 col=print3(.13+.36*g+.31*ink0,ink,lead,china);
    vec2 uv=vec2(.47+.29*x+.29*flow*z,.99-.78*rim0);
    vec4 town0=texture(town,flip(uv));
    vec3 printed=print3(.34+.47*g+.31*ink0,lead,china,white);
    printed=mix(printed,print3(town0.r,ink,lead,vellum),town0.a);
    printed=mix(printed,ink,stroke(rim0,.11));
    printed=mix(printed,z>.0?mint:vermilion,stroke(rim0-.059,.009));
    printed=mix(printed,white,stroke(rim0-.018,.011));
    col=mix(col,printed,smoothSign(rim0));
    for(int i=0;i<14;i++){
        float j=float(i);
        float angle=hash(j+.91)*TAU;
        float go=hit(8671.+1.71*j,18.);
        vec2 chip=rot(q,angle);
        float along=chip.x-go*(1.13+1.19*hash(j+.41));
        float span=.11+.13*hash(j+.99);
        float w=.021*(1.-.91*sat(abs(along)/span));
        float shard=stroke(chip.y,.012+w)*stroke(along,span)*go;
        col=mix(col,i%5==0?mint:ice,shard);
    }
    float trail=track+.093*sq(x);
    float w=.007+.031*max(0.,-x)*b;
    col=mix(col,white,stroke(trail,w)*smoothSign(-x));
    col=mix(col,mint,stroke(trail+w*1.13,.007)*smoothSign(-x));
    col=spark(col,q,.033+.061*a+.097*b-.067*c+.043*d,.32,1.68);
    return col;
}

void main(){
    if(f<8635.)finish(impression());
    else if(f<8670.)finish(unpeel());
    else finish(release());
}
