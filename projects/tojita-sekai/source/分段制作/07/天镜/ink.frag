#version 330
uniform sampler2DArray paint;
uniform float f;
uniform vec3 org;
in vec2 tc;
in vec3 motion;
in vec3 geo;
flat in vec4 plate;
layout(location=0) out vec4 col;
layout(location=1) out vec4 mv;
vec3 ink=vec3(.016,.036,.166),teal=vec3(.061,.86,.82),chalk=vec3(.973,.986,.98),blue=vec3(.058,.278,.84),pink=vec3(.96,.085,.298);
vec3 wash(float t,vec3 a,vec3 b,vec3 c){
    return mix(mix(a,b,smoothstep(.014,.53,t)),c,smoothstep(.48,1.01,t));
}
vec3 toner(float i,float g){
    if(i<1.5)return wash(g,vec3(.071,.20,.51),vec3(.66,.787,.94),chalk);
    if(i<2.5)return wash(g,vec3(.01,.019,.083),vec3(.025,.122,.331),vec3(.18,.421,.813));
    if(i<3.5)return wash(g,ink,blue,vec3(.895,1.,1.));
    if(i<4.5)return wash(g,vec3(.122,.02,.18),pink,vec3(1.,.853,.817));
    if(i<5.5)return wash(g,vec3(.009,.063,.236),vec3(.05,.728,.74),vec3(.88,1.,.937));
    if(i<6.5)return wash(1.-g,ink,vec3(.34,.536,.91),chalk);
    if(i<7.5)return wash(g,vec3(.143,.404,.87),vec3(.825,.97,1.),vec3(.99,.965,.887));
    return ink;
}
void main(){
    int id=int(plate.x+.5);int mode=int(plate.z+.5);
    float t=plate.y;
    float z=1./gl_FragCoord.w;
    vec2 q=tc;
    if(mode==11)q.y+=(f-plate.w)*.018;
    if(mode==12)q.x+=(f-plate.w)*.009;
    vec2 at=1.-abs(1.-mod(q,2.));
    vec4 pix=textureGrad(paint,vec3(at,id),dFdx(tc),dFdy(tc));
    if(id==4 || id==2 || id==7 || id==16 || id==8 || id==5){
        float edge=min(min(q.x,1.-q.x),min(q.y,1.-q.y));
        float nick=.016*sin(128.*q.x+7.*sin(q.y*47.))+.014*sin(117.*q.y+4.*sin(q.x*41.));
        if(edge<.039+nick)discard;
    }
    if(pix.a<.4)discard;
    float g=dot(pix.rgb,vec3(.304,.587,.109));
    float tooth=texture(paint,vec3(geo.xz*.047+geo.y*.053,20)).r;
    vec3 c=t<.5?pix.rgb:toner(t,g);
    if(id==0){
        if(t==1.)c=chalk;
        if(t==2.)c=vec3(.019,.09,.36);
        if(t==3.)c=blue;
        if(t==4.)c=pink;
        if(t==5.)c=teal;
        if(t==6.)c=vec3(.55,.731,.95);
        if(t==7.)c=vec3(.995,.92,.82);
        if(t==8.)c=ink;
        if(t==9.)c=vec3(.84,1.,1.);
        if(t==10.)c=vec3(.982,.41,.64);
        c+=.052*(tooth-.47);
    }
    if(id>=11 && id<=13){
        vec2 a=tc-.5;
        float rim=.485*pow(max(.0,cos(3.14159*(a.y-.044))),.57)*(.89-.44*a.y);
        if(abs(a.x)>rim)discard;
        g=clamp(dot(pix.rgb,vec3(.39,.60,.01))+.21*sin(tc.y*2.4+1.),0.,1.);
        c=toner(t,g);
        c=mix(c,vec3(.995,.964,.871),(.67+.33*g)*(1.-smoothstep(.001,.016,rim-abs(a.x))));
    }
    if(mode==13){
        vec2 n=abs(q-.5);
        if(n.x> .47-.41*n.y || n.y>.49)discard;
        if(n.x>.44-.41*n.y)c=chalk;
    }
    if(mode==14){
        vec2 n=abs(q-.5);
        if(n.x>.495-.31*n.y)discard;
        c=mix(c,chalk,smoothstep(.477,.487,n.x+.31*n.y));
    }
    if(mode==15){
        float a=sin(q.x*103.72);
        if(a<-.914)discard;
        c=mix(c,ink,smoothstep(.85,.97,a)*.78);
    }
    if(mode==17){
        vec2 p=tc*2.-1.;
        if(dot(p,p)>1.)discard;
        c=mix(c,ink,smoothstep(.96,.98,dot(p,p)));
    }
    if(mode==19){
        float s=min(min(q.x,1.-q.x),min(q.y,1.-q.y));
        if (s<.037)c=mix(ink,chalk,step(.014,s));
    }
    if(mode==7){
        float a=smoothstep(-.2,2.,f-plate.w);
        c=mix(c,vec3(.878,.992,.98),a*.6);
        c*=.78+.22*smoothstep(.0,.08,tc.x);
    }
    if(mode==6){
        vec2 hit=geo.xy-vec2(18.,212.);
        float r=length(hit);
        vec2 sheet=hit/vec2(116.,92.)+.5;
        vec3 tower=texture(paint,vec3(sheet,3)).rgb;
        vec3 bank=texture(paint,vec3(hit*.012+.5,1)).rgb;
        float seam=hit.y-.21*hit.x+.013*hit.x*hit.x;
        float high=step(.0,seam);
        g=dot(tower,vec3(.24,.5,.26));
        c=toner(2.,g)*(.36+.63*bank.g)+bank.rgb*.055;
        float at=smoothstep(8838.,8845.,f);
        c+=exp(-abs(seam)*6.)*mix(pink,teal,high)*.81;
        c=mix(c,chalk,1.-smoothstep(.019,.056,abs(seam)));
        c+=vec3(.075,.422,.83)*exp(-.95*r)*at;
        float a=smoothstep(8844.,8854.,f);
        c=mix(c,toner(6.,g),a*(.63+.34*bank.g));
        if(f>8861.)c=mix(c,toner(4.,g),smoothstep(8862.,8869.,f));
    }
    // Ink loses contrast in the distant air, without drawing a transparent foreground.
    float dust=smoothstep(32.,106.,z);
    vec3 sky=mix(vec3(.605,.79,.98),vec3(.045,.096,.322),smoothstep(8720.,8772.,f)*(1.-smoothstep(8862.,8885.,f)));
    c=mix(c,sky,dust*.93);
    c+=.019*(tooth-.5);
    col=vec4(c,1.);
    mv=vec4(.5+.5*motion.xy/max(.12,motion.z),z,1.);
}
