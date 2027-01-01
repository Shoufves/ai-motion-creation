#version 330
uniform sampler2DShadow sunlight;
uniform sampler2D paint,foam,grid,cirrus;
uniform vec3 org;
uniform float f;
in vec2 tc;
in vec3 pos,raw,trail;
flat in vec3 dye;
flat in float mode;
layout(location=0) out vec4 col;
layout(location=1) out vec4 mv;
const vec3 blue=vec3(.044,.239,.731),ink=vec3(.012,.047,.197),coral=vec3(1.,.18,.38),ice=vec3(.829,1.,.972);
float sat(float v){return clamp(v,0.,1.);}
float line(float x,float h){float d=max(.00002,fwidth(x)*.63);return 1.-smoothstep(h-d,h+d,abs(x));}
vec2 tile(vec2 x){return 1.-abs(1.-mod(x,2.));}
vec3 ivory(float a){
    return mix(mix(vec3(.085,.219,.56),vec3(.663,.801,.958),smoothstep(0.,.59,a)),vec3(1.,.97,.925),smoothstep(.46,1.,a));
}
float shadow(vec3 p,vec3 normal){
    vec2 at=(p.xy-vec2(924.,-280.)+p.z*vec2(.781,-.461))/3240.+.5;
    float z=.5-p.z/1820.-.00052;
    vec2 s=1./vec2(textureSize(sunlight,0));
    float g=0.;
    for(int j=-1;j<=1;j++)
      for(int i=-1;i<=1;i++)g+=texture(sunlight,vec3(at+vec2(float(i),float(j))*s,z));
    return g/9.;
}
vec3 skyLeaf(vec3 n,float kind){
    float side=2.*dye.x-1.;
    float x=tc.x;
    vec2 st=vec2(.07+(raw.x+1620.)/3410.,.15+(raw.y+1500.)/2020.);
    st=st+vec2(.039*sin(st.y*6.42),.031*cos(st.x*7.55));
    vec3 art=texture(paint,tile(st)).rgb;
    vec3 sc=texture(foam,tile(st*vec2(.86,1.25)+.264)).rgb;
    float tone=texture(foam,tile(vec2((raw.x+raw.z)*.006,raw.y*.0037))).r;
    float seam=sat(1.-x/130.);
    float light=smoothstep(8400.,8510.,f);
    float graft=smoothstep(0.,.78,abs(n.x)*.8+abs(n.y)*.44);
    vec3 c=art*.89+.106;
    vec2 bank=vec2(.46+(raw.x-594.+.67*(raw.y-900.))/1638.,.49+(raw.y-746.)/1057.);
    vec4 inkcloud=texture(cirrus,vec2(.5,0.)+.5*clamp(bank,vec2(.012),vec2(.981)));
    c=c*(1.-inkcloud.a)+inkcloud.rgb;
    c*=1.-light*(.04+.19*pow(sc.g,2.)+.27*graft);
    c+=.092*(tone-.34)+vec3(.09,.13,.23)*light;
    float rift=raw.y+.013*raw.x+.007*raw.z;
    float panel=fract((rift-.14*tc.x)/162.);
    float caulk=smoothstep(.004,.018,panel);
    float stripes=smoothstep(.032,.076,fract((rift+.149*tc.x)/12.6));
    c*=1.-light*(.211*(1.-caulk)+.047*(1.-stripes));
    if(kind==41.){
        float web=fract(tc.x/31.+.0009*raw.y);
        c=mix(ink,vec3(.077,.437,.805),sc.r*.69+tone*.29);
        c+=vec3(.11,.26,.341)*smoothstep(.87,.98,web);
        c*=.56+.44*smoothstep(.02,.03,panel);
        c+=vec3(.17,.38,.54)*step(.985,fract(raw.y*.026))*step(.18,web);
    }
    if(kind==42.)c=ink+.48*sc.b*blue+.15*ice*step(.8,stripes);
    if(kind==43.)c=mix(vec3(1.,.98,.84),ice,dye.x);
    if(kind==44.)c=mix(ice,coral,step(.93,dye.g))*(.59+.32*sc.r);
    if(kind==45.)c=mix(vec3(.173,.446,.78),ice,tone*.66);
    if(kind==46.)c=mix(c,dye.g<.25?ink:ice,.72);
    if(kind==40.){
        float fold=1.-smoothstep(42.,207.,abs(x-262.+70.*sin(.008*raw.y)));
        c*=1.-light*fold*.29*(.36+.64*sc.b);
    }
    float over=1.-smoothstep(4.,38.,x);
    float roll=.14+.39*smoothstep(.17,.98,abs(n.x));
    if(kind>=42. && kind<=44.)roll*=.16;
    c=mix(c,c*vec3(.32,.58,.94),roll*light);
    float speed=smoothstep(8269.,8329.,f);
    float heat=exp(-abs((raw.y+1610.)/48.-f+8282.)*.264);
    vec3 hot=mix(coral,ice,dye.x);
    c+=hot*pow(over,3.)*(.25+heat*1.42+.08*sin(f*.17));
    c+=vec3(.11,.39,.94)*seam*seam*(.61*heat+.25);
    c=mix(c,vec3(.31,.61,.99),.64*(1.-light)*(1.-smoothstep(24.,81.,x)));
    c=mix(c,side>0.?ice:coral,(1.-light)*.81*(1.-smoothstep(2.,11.,x)));
    if(kind==46.||kind==44.)c=mix(art,c,.04+.96*light);
    c=mix(c,vec3(1.),(1.-smoothstep(1.,3.7,x))*speed*mix(1.,.07,light));
    return c;
}
void main(){
    vec3 n=normalize(cross(dFdx(pos),dFdy(pos)));
    if(dot(n,org-pos)<0.)n=-n;
    float z=1./gl_FragCoord.w;
    vec3 light=normalize(vec3(-.781,.461,1.));
    float diff=sat(dot(n,light));
    float spec=texture(foam,tile(raw.xy*.0018+raw.z*.00031)).g;
    vec3 c=dye;
    if(mode<30.){
        float lit=shadow(raw,n);
        float depth=1.-smoothstep(-85.,6.,pos.z);
        vec3 sky=vec3(.384,.515,.782)+.14*diff;
        c*=mix(sky,vec3(.57,.681,.83)+vec3(.67,.54,.35)*diff,lit);
        c+=.037*spec;
        if(mode==7.||mode==10.||mode==11.||mode==12.){
            float r=length(raw.xy-vec2(924.,-280.));
            float l=smoothstep(335.,444.,r);
            vec3 water=texture(foam,tile((raw.xy+vec2(.81,.24)*f)*.00149)).rgb;
            if(r<444.)c=mix(ink,vec3(.001,.655,.78),.18+.68*l);
            c=mix(c,water,.15+.30*l);
            c+=.23*pow(spec,4.);
            c*=.61+.39*lit;
        }
        if(length(pos.xy-raw.xy)>900.){
            if(length(pos.xy-vec2(924.,-280.))<514.)discard;
            vec3 horizon=texture(grid,tile(vec2(.33,.27)+pos.xy*.00052)).rgb;
            c=mix(c,vec3(.29,.39,.69)+.54*horizon,.79);
        }
        c=mix(c,blue,.28*depth);
    }else if(mode<40.){
        float lit=shadow(raw,n);
        float scatter=smoothstep(-1.,.8,n.z);
        float g=texture(foam,tile(vec2(raw.x-raw.y*.29,raw.z+raw.y*.63)*.019)).r;
        vec3 paint0=ivory(.03+.32*diff+.33*lit+.18*scatter+.13*spec+.064*g);
        c=dye*mix(paint0,vec3(1.),.19);
        if(mode==30.||mode==31.){
            float w=tc.x-.5;
            float bands=w*(16.+tc.y*2.);
            float joint=line(fract(bands)-.5,.015);
            float line0=line(fract(7.*tc.y+.58*w*w)-.5,.012);
            float lip=smoothstep(.44,.48,abs(w))+.5*smoothstep(.9,.99,tc.y);
            c+=.046*cos(bands*6.283);
            c=mix(c,ink,.29*(joint+.36*line0));
            c*=1.-.29*lip*spec;
            if(tc.y>.887 && tc.y<.923)c=mix(c,coral,.38*smoothstep(.31,.40,abs(w)));
            c+=.048*g;
        }
        if(mode==32.){
            float slot=fract(tc.x*42.);
            c=mix(c,c*.54,.63*(1.-smoothstep(.19,.22,slot)));
        }
        float rim=pow(1.-sat(dot(n,normalize(org-pos))),3.);
        c+=vec3(.051,.123,.179)*rim;
    }else if(mode<47.)c=skyLeaf(n,mode);
    else if(mode==47.||mode==48.){
        c=dye*(vec3(.311,.479,.823)+.59*diff+.15*spec);
        if(mode==48.)c+=vec3(.086,.21,.32)*smoothstep(.91,.96,fract(tc.x*12.));
    }else if(mode==50.){
        float r=abs(tc.y+.031+.204*(tc.x-.071));
        vec2 q=tc-vec2(.071,-.031);
        vec3 haze=texture(foam,vec2(.5)+tc*vec2(.54,.87)).rgb;
        c=vec3(.014,.039,.137)+.06*haze;
        float burst=smoothstep(8282.6,8285.,f);
        c+=mix(coral,ice,dye.x)*exp(-r*84.)*(.72+burst);
        c+=vec3(.17,.53,.89)*exp(-length(q)*10.);
        c=mix(c,vec3(1.),line(r,.00185+.0037*burst));
    }
    if(mode!=50.){
        float air=smoothstep(510.,2450.,z);
        float tosky=smoothstep(8418.,8508.,f);
        vec3 pale=mix(vec3(.83,.909,.994),vec3(.167,.426,.782),tosky);
        if(mode>=40.)air*=mix(.64,.36,tosky);
        air=mix(air,1.,smoothstep(2240.,3280.,z));
        c=mix(c,pale,air*.87);
    }
    col=vec4(c,1.);
    mv=vec4(.5+.5*trail.xy/max(.03,trail.z),z,1.);
}
