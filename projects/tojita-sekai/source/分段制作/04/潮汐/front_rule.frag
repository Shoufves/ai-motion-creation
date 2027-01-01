#version 330
//common
uniform sampler2D sky, hull, clasp, foam, city, curl;
uniform vec4 state;
uniform float speed;

vec3 strike(vec3 col,float x,float z,float time,float s){
    if(time<=0.||time>=11.4||z<=0.)return col;
    // A shoreline in the top rail, and a near breaker below it. Each is
    // progressively sheared into horizontal pieces travelling at its own rate.
    float part=floor(z*(s>0.?37.:24.));
    float jitter=fract(sin(part*123.57)*3111.32);
    float tear=smoothstep(2.,7.5,time);
    float p=(x+2.9-time*.626)-(1.-tear)*z*.43;
    float shift=tear*(jitter-.4)*3.6;
    float w=s>0.?3.3:4.25;
    float sx=(p+shift)/(w+tear*3.4)+.5;
    float reach=s<0.?.85:.69;
    float m=z/reach;
    float dh=1.-m+.11*tear*(jitter-.52);
    vec2 uv=vec2(sx,dh);
    vec4 A=s>0.?texture(city,uv):texture(curl,uv);
    float j=.28*fleck(vec2(p*.25,z*1.9))+.2;
    float visible=step(0.,sx)*step(sx,1.)*band(m-.59,.59);
    float debris=fract(sin(floor(z*147.)*47.2)*184.19);
    float fringe=sx+.053*(debris-.43)+.12*(jitter-.4);
    float scuff=smoothstep(.04,.16,fringe)*(1.-smoothstep(.76,.91,fringe));
    float fade=smoothstep(.0,1.8,time)*(1.-smoothstep(7.,11.4,time));
    float gate=visible*A.a*scuff*fade;
    vec3 mid=s>0.?rose:aqua;
    vec3 ink=engraved(A.r*.94+j*.41,indigo,mid,chalk);
    col=mix(col,ink,gate);
    float slice=band(fract(z*27.)-.5,.012+.145*tear);
    float film=step(0.,sx)*step(sx,.9)*step(jitter,.43)*slice*fade*scuff;
    col=mix(col,mid,.81*film);
    return col;
}

void main(){
    float a=state.x, b=state.y, shut=state.z, open=state.w;
    float tick=f-4350.;
    vec2 p=pos;
    float y=p.y-.152+.044*a+.154*open;
    float grain=fleck(vec2(p.x*.054-speed*.86,y*5.6));
    float inkgrain=fleck(vec2(p.x*.117-speed,y*1.83));
    float brush=.62*grain+.38*inkgrain;
    float pinch=1.+.93*b+4.47*shut;
    float stripe=(y-.014)*pinch;
    float skim=1.-smoothstep(.03,.986,a);
    vec2 film=vec2(.26 + (.076*skim+.012)*(p.x-2.6*speed) + brush*.135,
              .45-(y+.355)*.17);
    vec3 calm=texture(sky,film).rgb;
    vec3 streak=tone(.48+.48*brush+.11*sin(y*31.+inkgrain*5.),
                     indigo,blue,ice);
    streak=mix(streak,indigo,.27+.54*shut+.16*sat(-y));
    vec3 col=mix(calm,streak,.32+.58*a+.09*b);
    // A single exposure of the hull and clasp. The two colour plates travel
    // at different velocities, but the caliper holding the line never rotates.
    float wide=.38+3.25*a+2.6*b;
    vec2 uv=vec2(.5+(p.x-.35+1.51*a+.29*b)/(2.77*(1.+wide)),
                       .5-stripe*(1.03+1.51*a));
    uv.x+=.058*brush;
    vec4 body=texture(hull,uv);
    col=mix(col,indigo,band(stripe-.016,.43+.055*brush)*.92);
    col=mix(col,tone(body.r,indigo,blue,ice),body.a);
    float joint=texture(clasp,uv-vec2(.19*a+.036,0.)).a;
    col=mix(col,rose,joint);
    float r=stripe+.037;
    float front=smoothstep(1.,4.,tick)*(1.-smoothstep(11.,15.,tick));
    float eraseTop=front*edge(p.x-.61*(tick-6.)+.7+brush);
    float eraseLow=front*edge(.61*(tick-8.8)-p.x-.2+brush);
    col=mix(col,aqua,band(r+.195,.031+.021*brush)*(1.-eraseLow));
    col=mix(col,ice,band(r+.268,.005));
    col=mix(col,ice,band(r-.39,.005+.006*brush));
    col=mix(col,blue,band(r-.198,.052+.029*brush));
    col=mix(col,rose,band(r-.145,.046+.013*brush)*(1.-eraseTop));
    float tip=.107*front*edge(-.63-p.x+.64*(tick-6.6)+brush*.32);
    col=mix(col,chalk,band(r,.079+.017*brush+tip));
    col=mix(col,ice,band(r+.129,.004));
    col=mix(col,indigo,band(r-.072,.005));
    float dashes=step(.48,.5+fleck(vec2(p.x*.64-tick*.163,y*3.3)));
    col=mix(col,chalk,band(stripe+.334,.004)*dashes);
    col=mix(col,ice,band(stripe-.311,.009)*dashes);
    for(int i=0;i<9;i++){
        float j=float(i);
        float shift=sign(cos(j*3.))*((.33+j*.094)*(1.-shut*.32));
        float x0=fract(.245*p.x-tick*(.047+.012*j)-.41*j);
        float leave=band(x0-.5,.105+.077*sin(j*12.));
        float line=band(y-shift,.0019+.004*fract(j*.45)+.008*pow(fract(j*.61),3.));
        col=mix(col,(i==5||i==1)?rose:(i==4?aqua:ice),leave*line);
    }
    col=strike(col,p.x,y-.084,tick-.9,1.);
    col=strike(col,p.x,-y-.115,tick-4.2,-1.);
    // The shutter opens on the same line, in two crescents.
    if(open>0.){
        float dx=p.x+.59;
        float rad=max(.0,dx)*open;
        float v=abs(y);
        float ey=.73*open*(.15+max(.0,sin(sat(.28*dx)*3.04)))+.028;
        float ocean=texture(bay,mirror(vec2(.54+.146*p.x-speed*.18,.48+v*.69))).r;
        float cloud=texture(foam,mirror(vec2(.41+p.x*.252-speed*.66,.74-(v-ey)*.72))).r;
        vec3 face=engraved(.92*(y<0.?ocean:cloud),indigo,blue,ice);
        face=mix(face,indigo,.28*sat(1.-v));
        float wall=v-ey;
        float rim=wall+.181*(cloud-.54)*open;
        vec3 roll=engraved(.22+.52*ocean+.48*cloud,indigo,y>0.?rose:aqua,chalk);
        face=mix(face,roll,band(rim,.079));
        face=mix(face,ice,band(wall-.109,.008));
        face=mix(face,indigo,edge(-wall-.058));
        face=mix(face,blue,band(wall+.085,.031));
        face=mix(face,y>0.?rose:aqua,band(wall+.048,.017));
        face=mix(face,chalk,band(wall+.011,.013));
        face=mix(face,blue,band(wall+.162,.003));
        face=mix(face,chalk,band(y,.008+.048*sqrt(rad)));
        col=mix(col,face,smoothstep(.0,.72,open));
    }
    page(col);
}
