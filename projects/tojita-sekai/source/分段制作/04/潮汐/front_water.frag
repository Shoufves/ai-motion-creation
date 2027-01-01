#version 330
//common
uniform vec4 hub,rolls,release,call;
uniform int stage;
uniform sampler2D bank,foam,bend,cliffs,rays;

vec3 cutWater(vec3 room,vec2 p,float side,float travel,float wide,float curl,float strike){
    float slab=p.x;
    float x=max(0.,slab);
    float depth=side*p.y;
    float spring=1.-smoothstep(.01,.69,call.x);
    float flare=sin(sat(x*.28)*3.04);
    float windup=sat(1.33*x);
    float turn=1.54*curl;
    float foot=.012+.038*hub.w+.041*spring;
    float c=side>0.?1.18:.83;
    float lift=side>0.?release.y:release.z;
    float scoop=sin(x*1.72-.45)*.25;
    float slope=mix(.073+wide*c*.27, .096+.64*lift-.51*release.w, release.x);
    float fold=sin(sat(.302*x)*3.07);
    float h=foot+x*slope+fold*(turn*(.68+side*.245)+.14*wide)+.104*wide*windup;
    h=mix(h,.115+.73*flare,spring);
    h+=.09*(1.-spring)*scoop*side;
    float seam=depth-h;
    float slide=travel*(side>0.?1.07:1.51);
    float dist=slab/(1.+.18*x);
    float rip=.27+.71*windup;
    vec2 coord=vec2(.46*dist-slide*.51,.39-.73*seam);
    float tooth=fleck(vec2(.154*slab-slide,seam*4.4));
    float fibers=fleck(vec2(.637*slab-slide*1.51,seam*16.2));
    float dry=tooth*.72+.28*fibers;
    vec4 skyline=texture(bank,mirror(vec2(.336*dist-.36*slide,.90+seam*.884)));
    vec4 wash=texture(bend,mirror(vec2(.262*dist-.32*slide,.29+.41*seam)));
    float pillar=texture(cliffs,mirror(vec2(.214*dist-.44*slide,.49-.387*seam))).r;
    float cloud=texture(foam,mirror(coord+vec2(.19,.25))).r;
    float wave=texture(bay,vec2(mirror(vec2(.391*dist-slide*.55,0.)).x,
                      .49+.47*sat(abs(seam)*.94))).r;
    vec3 lip=side>0.?rose:aqua;
    if(stage==1)lip=side>0.?aqua:rose;
    float pool=slab+(.015+spring*4.-.226*release.x);
    float arc=band(depth-.38*h,.31*h);
    vec3 face=mix(indigo,blue,.12*arc+.29*release.x*windup);
    face=mix(face,blue,.32*arc*wave);
    float stripe=seam+.042*dry*rip;
    float cut0=seam-rip*(cloud-.32)*(.044+.30*call.x-.21*release.x);
    float lo=seam+rip*(.11+.16*wide);
    vec3 surf=engraved(.16+.71*wave+.41*cloud,blue,aqua,chalk);
    if(side>0.)surf=engraved(.34+cloud*.75+dry*.38,blue,ice,chalk);
    vec3 etch=engraved(.11+pillar*.7+.37*wash.r,indigo,blue,ice);
    if(stage==1)etch=engraved(.15+.54*pillar+.24*wash.r,indigo,lip,chalk);
    if(stage==3)etch=engraved(.23+.71*wave+.22*cloud,indigo,side>0.?blue:aqua,ice);
    // The leading white of the wave is the torn edge of a reverse-printed city.
    face=mix(face,etch,edge(.02-stripe)*edge(lo+.115*rip));
    float town=skyline.a*edge(-seam-.067)*edge(seam+.74)*windup;
    vec3 city=engraved(skyline.r,indigo,blue,ice);
    if(stage==1)city=engraved(skyline.r,indigo,lip,chalk);
    face=mix(face,city,town*(1.-release.x)*call.x);
    face=mix(face,indigo,band(lo+.059*rip,.027*rip));
    face=mix(face,ice,band(lo+.094*rip,.003));
    face=mix(face,lip,band(lo+.047*rip,.014*rip));
    face=mix(face,lip,band(stripe+.046*rip,.026*rip+.019*spring));
    face=mix(face,chalk,band(stripe-.004,.015+.018*strike));
    face=mix(face,surf,edge(stripe-.017));
    float outer=seam-.11-.09*wide;
    float foamEdge=outer+.078*rip*dry-.092*rip*cloud;
    vec3 under=mix(room,surf,.35);
    if(side<0.&&stage<3)under=mix(under,etch,wash.a*.7);
    face=mix(face,under,edge(foamEdge)*.56);
    float peel=release.x*(.08+.847*lift)*(1.-release.w*.89);
    float displaced=seam-rip*.177-peel*x;
    vec3 emboss=engraved(.19+.62*pillar+.32*dry,indigo,lip,chalk);
    face=mix(face,emboss,band(displaced,.104*release.x*rip)*release.x);
    face=mix(face,chalk,band(displaced-.113*rip,.009)*release.x);
    face=mix(face,indigo,band(displaced+.107*rip,.007)*release.x);
    float gate=edge(pool-(.79+.62*release.x)*depth)*edge(.3*rip+.09*wide+.27*release.x+.81*peel*x-cut0);
    gate=mix(gate,gate*edge(h+.32*x*(1.-release.w)-depth),release.x);
    vec3 col=mix(room,face,gate);
    // An engraved bow-wave curls back from the horizon before the plate folds.
    float edge0=(depth-.09-.29*x-.33*slope*slab);
    float trail=texture(rays,vec2(.84*sat(slab*.36),.54+clamp(edge0*.89,-.51,.45))).a;
    float rails=step(.04,slab)*band(edge0,.31*x)*trail;
    col=mix(col,lip,.39*rails*call.x*sat(1.2-1.1*release.x));
    return col;
}

void main(){
    vec2 p=swivel(pos-hub.xy,hub.z);
    float travel=rolls.x;
    float curl=rolls.y;
    float wide=rolls.z;
    float strike=rolls.w;
    float finalPress=release.w;
    float layer=p.y+.19+.13*sin(p.x*1.7-travel*1.8)*call.x*(1.-release.x);
    float foamField=texture(foam,mirror(vec2(.32*pos.x-.26*travel,.77-.47*pos.y))).r;
    float trough=texture(bay,vec2(mirror(vec2(.29*pos.x-.351*travel,0.)).x,
                           .48+.47*sat(-layer))).r;
    float cloud=texture(bay,mirror(vec2(.51+.248*pos.x-.059*travel,.446-.341*layer))).r;
    float dry=fleck(vec2(.22*p.x-.76*travel,p.y*1.84));
    vec3 sea=engraved(.24+trough*.67+.14*dry,indigo,blue,ice);
    vec3 sky=engraved(.058+cloud*.84+.27*foamField,blue,ice,chalk);
    if(stage==1){
        sky=engraved(.08+cloud*.53+.52*foamField,indigo,blue,ice);
        sea=engraved(.1+trough*.85+.2*dry,indigo,blue,aqua);
    }
    if(stage==3)sky=engraved(.17+cloud*.8+.3*foamField,blue,ice,chalk);
    float fold=layer+.072*(foamField-.33);
    vec3 room=mix(sea,sky,edge(fold));
    // Blue, then pink, then white are exposed as the banks exchange height.
    vec2 tide=vec2(.385*p.x+.179*travel,.82+.94*fold);
    vec4 head=texture(bend,mirror(tide));
    vec3 bank=engraved(head.r,indigo,blue,ice);
    room=mix(room,bank,head.a*(1.-smoothstep(.36,.55,abs(fold)))*call.x*(1.-release.x));
    vec3 early=engraved(.93*(p.y<0.?trough:foamField),indigo,blue,ice);
    room=mix(early,room,call.x);
    // Diverging turbulent wake and solid, much slower moving outer sea.
    float side=p.y>=0.?1.:-1.;
    vec3 col=cutWater(room,p,side,travel,wide,curl,strike);
    float r=max(0.,p.x);
    float narrow=(.006+.043*sqrt(r))*(1.-release.x)*(1.-.83*call.y);
    float guide=band(p.y,narrow)*edge(p.x);
    col=mix(col,chalk,guide);
    float arc=p.y+.049+.033*pow(r,1.86);
    col=mix(col,aqua,band(arc,.006)*edge(p.x)*call.x);
    page(col);
}
