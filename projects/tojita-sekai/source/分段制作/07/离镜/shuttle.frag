//loom
vec3 reveal(){
    float a=mark(16.),b=mark(17.),c=mark(18.),d=mark(19.);
    float t=phase(8424.,8459.);
    float pan=.19*a+.26*b+.32*c+.5*d+t;
    float yaw=-.32+.21*a-.38*b+.17*c+.21*d;
    float size=3.75-2.11*a-.71*b-.23*c+.27*d+.39*drive(8459.,7.);
    vec2 anchor=vec2(-.38-.31*a+.33*b-.29*c-.21*d,-.01-.07*a-.36*b+.19*c-.06*d);
    vec2 v=rot(pos-anchor,yaw);
    vec2 q=v/size;
    float s=cloud(vec2(.43+.27*v.x-.097*pan,.71-.37*v.y));
    float g=cotton(vec2(.31+.21*pos.x+.079*pan,.94-.57*pos.y));
    float z=texture(slope,flip(vec2(.27+.38*v.x-.17*pan,.86+.38*v.y))).r;
    float face=.16+.39*s+.37*g+.19*z;
    vec3 col=print3(face,vec3(.425,.654,.98),ice,vellum);
    float shadow=q.y-.19-.66*q.x+.16*sq(q.x);
    col=mix(col,print3(.14+.34*g+.61*z,ink,lead,ice),
            stroke(shadow-.66,.11+.081*abs(q.x))*.67);
    col=mix(col,china,stroke(shadow-.496,.006));
    col=river(col,q,pan,.83+.31*c);
    col=brush(col,q,pan,.22*a+.43*b+.35*c,.68*pan,a-c+.49*d,1.-c+.39*d);
    // The nearer drawbar punches through the foreground on the fourth kick.
    float pass=phase(8448.,8459.);
    float k=pos.x-.71*pos.y+2.88-4.9*pass;
    float J=dust(vec2(k*.62,pos.y*.46));
    if(pass>.0){
        float hit0=stroke(k,.15+.087*J);
        vec3 metal=glaze(k/.15,.19+.42*z,china);
        col=mix(col,metal,hit0);
        col=mix(col,cobalt,stroke(k-.29,.013));
    }
    return col;
}

vec3 bearingPass(){
    float t=phase(8459.,8494.);
    float a=mark(20.),b=mark(21.),c=mark(22.),d=mark(23.);
    float seek=.48*t+.19*a+.32*b+.25*c+.19*d;
    float ride=.36+.42*a+.31*b-.23*c+.42*d;
    float tilt=.66+.12*a-.34*b-.31*c+.23*d;
    vec2 target=vec2(-.91+.38*a+.54*b+.66*c-.04*d,-.37+.37*a+.14*b-.17*c+.17*d);
    vec2 v=rot(pos-target,tilt);
    float sel=cloud(vec2(.12*pos.x-.069*seek,.92-.38*pos.y));
    float hard=stone(vec2(.39+.261*v.x-.52*seek,.46-.39*v.y));
    float roll=texture(kiln,flip(vec2(.58+.13*v.x+.21*seek,.61-.53*v.y))).r;
    float ribbon=cloud(vec2(.44+.32*v.x+.67*seek,.61-.55*v.y));
    vec3 col=print3(.24+.42*ribbon+.34*sel+.11*hard,lead,china,white);
    // Horizontal play of the opposing teeth, travelling at a different rate
    // on either side of the axle. Under light the city prints through the belt.
    float axis=v.y+.09*sq(v.x);
    float q=abs(axis);
    float step0=sign(axis);
    float x=v.x+step0*seek*1.34;
    float local=fract(x*2.47);
    float y=q-.71*ride+.079*sq(v.x);
    float dry=dust(vec2(x*.49,.47*y));
    vec3 surface=print3(.27+.29*roll+.38*hard+.11*dry,ink,lead,ice);
    surface=mix(surface,(axis>.0?mint:china),stroke(y,.021));
    surface=mix(surface,white,stroke(local-.58,.031)*stroke(y,.17));
    surface=mix(surface,white,stroke(y-.17,.009));
    float tooth=max(.0,1.-max(.0,-y-.03)*.54);
    float plate0=stroke(local-.52,.39*tooth)*smoothSign(y+.29);
    col=mix(col,surface,max(smoothSign(y-.08),plate0));
    col=mix(col,ice,stroke(y+.33,.004));
    col=mix(col,lead,stroke(y+.38,.011));
    col=mix(col,white,stroke(y+.4,.004));
    vec2 p=rot(v,-.29+.27*seek);
    float bias=1.+.19*p.x;
    vec2 centre=p/vec2(.81*ride,.71*ride*bias);
    centre*=1.-.81*drive(8494.,6.);
    col=heddle(col,centre,2.01*seek,.34+.34*b+.87*d);
    float hinge=pos.y+.14*pos.x+.97-.47*b-.46*c+1.68*d;
    float bar=hinge+.31*sq(.86*pos.x-.52*seek);
    vec3 front=print3(.19+.42*hard+.33*roll,ink,lead,ice);
    front=mix(front,mint,stroke(bar-.11,.026));
    front=mix(front,white,stroke(bar-.071,.009));
    col=mix(col,front,stroke(bar,.17+.11*abs(pos.x)));
    return col;
}

vec3 reeds(){
    float a=mark(24.),b=mark(25.),c=mark(26.),d=mark(27.);
    float t=phase(8494.,8529.);
    float drift=t*1.14+.34*a+.71*b+.43*c+.86*d;
    float swing=.48-.44*a-.29*b-.22*c+.16*d;
    vec2 centre=vec2(.63-.46*a-.52*b-.37*c+.48*d,.17+.11*a-.32*b-.13*c+.47*d);
    vec2 v=rot(pos-centre,swing);
    float sky0=cloud(vec2(.49+.21*v.x+.169*drift,.84-.35*v.y));
    float veil=cotton(vec2(.37-.19*v.x-.179*drift,.71-.31*v.y));
    vec3 room=print3(.19+.44*sky0+.38*veil,lead,china,vellum);
    float guide=v.y-.13*v.x-.091*sq(v.x);
    vec3 col=mix(room,white,smoothSign(-guide)*.66);
    col=mix(col,mint,stroke(guide,.021));
    col=mix(col,white,stroke(guide-.087,.009));
    float fov=1.19+.33*a-.31*b;
    for(int i=10;i>=0;i--){
        float j=float(i);
        float depth=.42+j*.58-drift;
        if(depth<.02)continue;
        float side=i%2==0?1.:-1.;
        vec2 p=v*depth/fov;
        float raised=.17+.44*sin(j*.64+3.11*drift);
        float ay=side*p.y+.24*raised;
        float edge0=p.x-.78*side+.23*ay-.28*sq(ay);
        float w=.088+.087*ay;
        float facing=texture(kiln,flip(vec2(.47+edge0*.29,.82-.64*ay))).r;
        float shin=stone(vec2(.18+edge0,.52-.34*ay));
        float centre=abs(edge0)-w;
        vec3 shank=print3(.39*shin+.31*facing+.28,ink,cobalt,vellum);
        shank=mix(shank,ink,smoothSign(-edge0));
        shank=mix(shank,side<0.?mint:china,stroke(edge0+.46*w,.018));
        shank=mix(shank,white,stroke(centre+.02,.014));
        float length0=step(.0,ay)*smoothSign(-centre);
        float dot0=length(vec2(edge0,ay))-.084;
        shank=mix(shank,white,stroke(dot0,.016));
        col=mix(col,shank,max(smoothSign(-dot0),length0));
        vec2 ink0=vec2(edge0,ay+.038);
        float wire=smoothstep(.0,.49,-ink0.x)*smoothstep(-1.16,-.39,ink0.x);
        col=mix(col,white,stroke(ink0.y,.005)*wire);
        float spray=cloud(vec2(.81*p.x+drift*.71,.74+.63*j-.51*ay));
        float spray0=dust(vec2(p.x*.57+.36*drift,1.37*ay));
        float yaw=ay+.11-.19*edge0+.17*sq(edge0)-.131*spray-.044*spray0;
        float bloom=smoothstep(-.79,-.11,edge0)*(1.-smoothstep(-.03,.03,edge0));
        vec3 vapour=print3(.27+.69*spray+.46*spray0,lead,china,white);
        col=mix(col,vapour,stroke(yaw,.074+.12*abs(edge0))*bloom);
        col=mix(col,white,stroke(yaw,.014+.031*spray)*bloom);
    }
    float pulse=dust(vec2(.18*v.x-.7*drift,.32*guide));
    float wake=cloud(vec2(.53+.34*v.x-.7*drift,.76-.68*guide));
    float lid=guide+.12+.24*v.x;
    col=mix(col,white,smoothSign(-lid+.19*pulse+.26*wake)*(1.-smoothstep(-.84,.19,v.x))*.47);
    col=spark(col,v,.046+.04*a-.041*b+.11*d,.13,1.1);
    return col;
}

vec3 nib(){
    float t=phase(8529.,8565.);
    float a=mark(28.),b=mark(29.),c=mark(30.),d=mark(31.);
    float turn=.24*a+.31*b+.22*c+.29*d+.41*t;
    vec2 anchor=vec2(-.29-.42*a+.61*b+.24*c-.22*d,.11-.13*a-.14*b+.31*c-.12*d);
    vec2 q=rot(pos-anchor,-.32-.27*a+.19*b+.41*c+.27*d);
    float x=q.x;
    float y=q.y-.13*sq(x);
    float flow=.77*turn;
    float fog=cloud(vec2(.53+.31*x-.37*flow,.64-.38*y));
    float foam=cotton(vec2(.31*x+.34*flow,.81-.51*y));
    float alt=stone(vec2(.33*x-.44*flow,.57+.19*y));
    float rough=dust(vec2(.316*x+.46*flow,.54*y));
    float swing=hit(8542.55,4.);
    float top=1.24-.32*a-.11*b-.43*swing-.26*c+.16*d;
    float field=y-.52*sq(x)+.24*x;
    vec3 col=print3(.14+.47*fog+.37*foam+.15*rough,lead,china,vellum);
    float carve=field-.21*fog+.16*rough;
    vec3 paint=print3(.12+.52*foam+.47*alt,ink,cobalt,vellum);
    col=mix(col,paint,smoothSign(carve+.24));
    float slit=y+.16*x-.071*sq(x);
    float lift=.017+.026*a+.111*b+.091*swing+.17*c+.59*d+.39*drive(8565.,7.);
    float paper=abs(slit)-lift*(.71+.37*abs(x));
    float nap=texture(kiln,flip(vec2(.54+.34*x-.47*turn,.87-.46*paper))).r;
    vec3 cloth=print3(.21+.47*nap+.36*alt,ink,cobalt,vellum);
    col=mix(col,cloth,stroke(paper,.09+.048*rough));
    col=mix(col,mint,stroke(paper-.061,.007));
    col=mix(col,white,stroke(paper-.014,.013));
    vec3 sky0=print3(.18+.59*foam+.34*fog,china,ice,white);
    col=mix(col,sky0,smoothSign(-paper));
    for(int i=0;i<8;i++){
        float j=float(i);
        float side=i%2==0?-1.:1.;
        float cut=hit(8530.+j*2.19,6.07);
        float pitch=.29-.09*turn;
        float y0=side*slit-lift*.81+.46*cut-.37*top;
        float x0=x+1.43-j*.41+.62*turn-pitch*y0;
        float profile=abs(x0)-.18-.11*y0;
        float ed=y0-.23*abs(x0)-.03*rough;
        float pressure=smoothSign(ed)*smoothSign(-profile);
        float ink0=cloud(vec2(.49+.87*x0,.74-.47*y0+.26*j));
        float silk=texture(kiln,flip(vec2(.53+x0*1.76,.81-.79*y0))).r;
        vec3 blade=print3(.14+.54*ink0+.42*silk,lead,china,white);
        blade=mix(blade,ink,stroke(profile+.02,.017));
        blade=mix(blade,mint,stroke(ed-.046,.021));
        blade=mix(blade,white,stroke(ed-.09,.011));
        col=mix(col,blade,pressure);
    }
    col=mix(col,white,stroke(slit-.046*rough,.004+.017*c));
    return col;
}
void main(){
    if(f<8459.)finish(reveal());
    else if(f<8494.)finish(bearingPass());
    else if(f<8529.)finish(reeds());
    else finish(nib());
}
