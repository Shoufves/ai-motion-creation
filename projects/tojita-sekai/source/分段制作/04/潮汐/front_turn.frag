#version 330
//common
uniform sampler2D bank,foam,cliffs,shore;
uniform vec4 hub,rolls,beat,sweep;

vec3 frame(vec3 base,vec2 p,float scale,float slot){
    float mark=mod(slot,4.);
    float side=mod(slot,2.)<1.?1.:-1.;
    float pull=.28*sin(slot*4.6)+.39*rolls.y;
    vec2 pt=swivel(p,.21*side+pull);
    float s=scale*(1.+.19*side);
    vec2 q=pt/s;
    q.x+=q.y*(.31+.28*side);
    q.x*=.81;
    q.y+=.088;
    q.x+=side*.16;
    float dist=length(q);
    float w=atan(-q.x,q.y)+1.57079633;
    float h=sin(w);
    float round0=dist-1.;
    float spine=round0-.04*cos(w*2.+slot*.97);
    float bulge=smoothstep(-.45,.93,h);
    float height=bulge*(.39+.13*side)+.094;
    float local=spine/height;
    float drift=rolls.x*.77+slot*.213;
    float fiber=fleck(vec2(w*.42-drift,local*.68));
    float band0=local+.033*fiber;
    vec2 atlas=vec2(.317*w-drift*.44,.79-.54*local);
    float emb=texture(shore,mirror(atlas)).r;
    vec4 city=texture(bank,mirror(atlas));
    float grain=texture(cliffs,mirror(vec2(.265*w-drift*.24,.34+.35*local))).r;
    vec3 hue=mark<1.?rose:mark<2.?aqua:mark<3.?ice:blue;
    vec3 ridge=engraved(.14+emb*.63+.21*grain+.15*fiber,indigo,blue,ice);
    ridge=mix(ridge,engraved(.18+.69*city.r,indigo,hue,chalk),city.a);
    ridge=mix(ridge,indigo,edge(-band0-.22));
    ridge=mix(ridge,hue,band(band0-.294,.094));
    ridge=mix(ridge,chalk,band(band0-.382,.013));
    ridge=mix(ridge,hue,band(band0+.491,.043));
    ridge=mix(ridge,ice,band(band0+.601,.017));
    float open=side*q.x+.4*h+1.37;
    float slip=side*.46*beat.z;
    float width=.61+.12*sin(slot*8.7);
    float end=clamp((h+.58+slip*.42)*2.9,.0,1.);
    float gate=edge(end*width-abs(band0))*edge(h+.58+slip*.42)*edge(open-.08);
    float fade=smoothstep(.173,.41,s)*(1.-smoothstep(2.63,4.3,s));
    vec3 col=mix(base,ridge,gate*fade);
    float thread=spine+.22*height+.074+.11*side;
    float wire=edge(h+.51)*band(thread,.0085);
    col=mix(col,chalk,wire*fade);
    float spar=q.x-.81*side+.56*q.y*q.y*side;
    float arch=sat(1.+q.y*1.33);
    float brace=band(spar,.036*arch)*edge(.0-q.y)*edge(.71+q.y);
    col=mix(col,hue,brace*fade);
    return col;
}

vec3 cutaway(vec3 base,vec2 p,float open,float seal){
    float u=-p.x;
    float height=max(0.,u);
    float amount=max(.0,1.-exp(-1.66*height));
    float tap=1.-exp(-3.27*height);
    float top=amount*1.054-.162*height+(1.-seal)*.38*tap;
    float bottom=-.34*height+.018*height*height-(1.-seal)*.73*tap;
    float y=(p.y-bottom)/max(.001,top-bottom);
    float lane=sin(1.78*u+.64*y+rolls.x*.39);
    vec2 uv=mirror(vec2(.149*u+.28*lane+.139*rolls.x,.141*u+.84*y));
    float face=texture(cliffs,uv).r;
    float plinth=texture(shore,mirror(uv+vec2(.18,.25))).r;
    float dx=.82*u+.17*(y-.5)*(y-.5)+.15*lane*lane;
    float slat=fract(dx+.4*rolls.x-.24);
    float dry=fleck(uv*vec2(1.4,1.7));
    vec3 leaf=engraved(.046+.61*face+.25*plinth,indigo,blue,ice);
    vec3 process=slat<.475?rose:aqua;
    leaf=mix(leaf,process,edge(.59-slat)*(.78+.22*dry));
    leaf=mix(leaf,indigo,band(slat-.62,.053));
    leaf=mix(leaf,indigo,band(fract(slat*13.)-.5,.046)*.63);
    leaf=mix(leaf,indigo,band(fract(y*13.)-.5,.04)*.53);
    float pool=.38+.24*seal+.23*y;
    vec2 ripple=vec2(.52*pow(abs(u),.36)+rolls.x*.33,.48*y+.34*lane);
    float down=texture(shore,mirror(ripple)).r;
    vec3 curl=engraved(.19+.56*down+.24*face+.12*plinth,indigo,blue,chalk);
    curl=mix(curl,aqua,band(lane-.88,.05));
    curl=mix(curl,chalk,band(lane-.78,.015));
    leaf=mix(leaf,curl,1.-smoothstep(.51*pool,pool,u));
    leaf=mix(leaf,indigo,edge(.39-height*2.48)*edge(.41-y));
    float leading=max(bottom-p.y,p.y-top);
    float lip=max(bottom-p.y-.112*height,p.y-top-.19*height);
    float rim=max(lip,-u);
    float aim=leading+.031*dry;
    vec3 frame=mix(chalk,indigo,edge(.021-lip));
    frame=mix(frame,chalk,band(aim,.011));
    vec3 ink=mix(frame,leaf,edge(-leading-.008));
    return mix(base,ink,edge(.012-rim)*open);
}

void main(){
    float tilt=hub.z-.22+.67*beat.x-.46*beat.y+.39*beat.z-.18*beat.w;
    vec2 t=swivel(pos-hub.xy,tilt);
    float drift=rolls.x;
    float depart=sweep.z;
    float flow=.26*t.x-.37*drift;
    float spray=texture(foam,mirror(vec2(flow,.82-.46*t.y))).r;
    float cloud=texture(bay,mirror(vec2(.22*pos.x-.11*drift,.34-.26*pos.y))).r;
    float dry=fleck(vec2(.34*t.x+.22*drift,2.1*t.y));
    float horizon=t.y+.149+.023*dry+.04*spray;
    float sea=texture(bay,vec2(mirror(vec2(.25*t.x-.81*drift,0.)).x,
                                .48+.49*sat(-horizon))).r;
    vec3 sky=engraved(.14+.47*cloud+.54*spray,indigo,blue,ice);
    vec3 water=engraved(.19+.82*sea+.13*dry,indigo,blue,ice);
    float slip=1.-smoothstep(.41,1.,beat.x);
    sky=mix(sky,ice,slip*.52);
    vec3 col=mix(sky,water,edge(-horizon));
    // Elliptical bridge leaves at projection depth, not a panning texture.
    float travel=1.29*(drift-2.47)+.58*sweep.w;
    for(int n=-1;n<6;n++){
        float slot=float(n)-floor(travel)-3.;
        float scale=.15*exp2((slot+travel+3.)*1.16);
        col=frame(col,t,scale,slot);
    }
    vec2 wake=swivel(pos-hub.xy,hub.z);
    float x=max(.0,wake.x);
    float w=abs(wake.y)-.3*x-.091*x*x;
    float crest=texture(foam,mirror(vec2(.314*x-drift*.68,.58-.49*w))).r;
    float arc=wake.y-.23*(beat.x-beat.w)*x*x;
    vec3 back=engraved(.22+.49*sea+.37*crest+.11*dry,indigo,blue,chalk);
    back=mix(back,wake.y<0.?aqua:ice,band(w+.175,.036));
    back=mix(back,ice,band(w+.057,.013));
    float bank0=step(.0,wake.x)*edge(.097*dry-w)*sat(1.28+.48*wake.y);
    col=mix(col,back,bank0);
    col=mix(col,chalk,band(arc,.011+.009*x)*edge(wake.x));
    float press=rolls.z;
    // The blue ellipse cuts a cavity in the pink print. Only its tip lands
    // on the following shot; the left hand root stays off the edge of the page.
    vec2 a=pos-hub.xy;
    float score=a.x-.65*a.y+.21*a.y*a.y;
    float lane=fract(.49*score-.41*drift+.69);
    float sun=texture(foam,mirror(vec2(.45*score+.24*drift,.16*score+.5*a.y))).r;
    float scratch=fleck(vec2(.61*score,1.81*a.y));
    float carve=length((a-vec2(2.4,-.84))*vec2(.68,.5))+.052*scratch;
    float curve=fract(.98*carve-.25*drift+.47);
    vec3 flower=mix(rose,chalk,edge((.94*sun-.46+.45*scratch)-.42*depart));
    flower=mix(flower,chalk,band(mix(lane,curve,depart)-.38,.16+.095*scratch));
    flower=mix(flower,rose,.38*printDots(pos,.47)*step(.63,lane));
    float gate=score-2.71+press*2.94+depart*2.66;
    col=mix(col,flower,edge(gate+.065*dry)*smoothstep(.0,.47,press));
    col=cutaway(col,a,press,depart);
    page(col);
}
