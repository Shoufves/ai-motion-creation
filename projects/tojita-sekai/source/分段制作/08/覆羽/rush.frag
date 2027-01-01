#version 330
uniform sampler2D city,cloud,lattice,sky,spires,billow,snow;

uniform float f;

in vec2 st;
in vec3 xyz,world;
flat in vec2 what;
out vec4 pixel;
const vec3 paper=vec3(.983,.973,.947),ink=vec3(.029,.071,.215),blue=vec3(.078,.23,.612),mint=vec3(.37,.95,.912),pink=vec3(.998,.25,.44);
float s(float a,float b,float t){return smoothstep(a,b,t);}
float band(float x,float thickness){return 1.-smoothstep(thickness,thickness+max(.00045,fwidth(x)),abs(x));}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    float u=st.x,v=st.y,kind=what.x,id=what.y;
    vec3 c=paper;
    vec3 tint=mod(id,2.)<.5?pink:mint;
    vec2 tx=rot(-.53)*(world.xz-vec2(0.,175.))/3.65;
    float L=length(tx);
    vec3 draught=texture(cloud,fract(tx*.047+.51)).rgb;
    float g=draught.g;
    float axis=(xyz.x/xyz.z)*.46+.5;
    float az=sin(f*.024+id*2.8);
    if(kind>=12.){
        vec2 film=vec2(abs(mod(.28+u*1.72+.217*id,2.)-1.),v);
        vec3 air=texture(cloud,vec2(.22+.68*u,.38+.39*v)).rgb;
        vec3 land=texture(city,rot(.13*id)*(vec2(u,v)-.5)*vec2(.43,.20)+.5).rgb;
        float hard=s(.29,.73,land.r+.08*air.g);
        float underside=s(-.33,.76,sin(u*9.+.215*world.z+id*.52));
        vec3 cobalt=mix(ink,blue,hard*.51+.32*air.r);
        vec3 print1=mix(cobalt,mix(paper,mint,.21),s(.44,.75,land.r+.1*air.g));
        float relief=.76+.24*underside;
        if(kind==12.){
            vec4 cloudInk=texture(spires,vec2(film.x,.02+v*.156));
            c=mix(cobalt,mix(blue,paper,hard),.48*relief);
            c=mix(c,cloudInk.rgb,.64*cloudInk.a);
            c=mix(c,ink,.77*band(v-.29,.023));
            c=mix(c,tint,.91*band(v-.096,.024));
            c*=vec3(.76,.84,.99)*relief;
        }else if(kind==13.||kind==17.){
            vec4 perforation=kind==13.?texture(spires,film):texture(lattice,film);
            if(perforation.a<.52||(kind==17.&&v<.267))discard;
            c=mix(ink,perforation.rgb,.57+.39*underside);
            if(kind==17.)c=mix(ink,blue,.12+.35*perforation.g);
            c=mix(c,paper,.39*band(v-.068,.018));
        }else if(kind==14.){
            float contour=sin(4.8*u+v*.27);
            c=mix(mix(ink,cobalt,.81),print1,.37+.1*contour);
            c=mix(c,paper,.84*band(v-.046,.021));
            c=mix(c,tint,.90*band(v-.78,.036));
        }else{
            c=mix(ink,blue,land.r*.71);
            c+=.051*air;
            c=mix(c,mix(paper,tint,.36),.82*band(v-.205,.042));
            if(fract(id)>.2)c=mix(paper,print1,.66);
        }
    }else if(kind==11.){
        vec2 ice=rot(-.62)*(world.xz-vec2(0.,175.))/vec2(398.,238.);
        vec2 map=vec2(.43,.52)+.42*tanh(ice*1.88);
        vec3 shore=texture(snow,map).rgb;
        c=mix(shore,shore*vec3(.35,.62,.83),.78*(1.-s(9.,41.,L)));
        c=mix(c,vec3(.73,.84,.99),.26*s(44.,250.,xyz.z));
    }else if(kind==1.){
        vec2 a=.5+tx*.0555;
        vec3 map=texture(city,a).rgb;
        float d=length(a-.5);
        vec2 sight=rot(-.33+f*.0011)*(a-.5)*2.6+vec2(.56,.38);
        float drift=s(9545.,9614.,f);
        sight+=vec2(.098,-.142)*drift;
        sight.y+=.006*sin(450.*a.x+f*.31+18.*cos(29.*a.y));
        vec3 mirror=texture(sky,sight).rgb;
        float shine=pow(1.-abs(sin(f*.055+(a.y-.5)*14.+(a.x-.5)*17.+.03*mirror.r)),4.);
        vec3 water=mix(blue*.76,mirror,.48+.33*shine);
        water+=.28*vec3(.27,.83,1.)*pow(min(d/.135,1.),7.);
        c=mix(water,map,s(.134,.1365,d));
        c=mix(c,paper,.39*band(d-.135,.00039));
        float lit=s(-.3,.42,sin(1.3*tx.x+.34*tx.y+f*.18));
        c=mix(c,c*vec3(.44,.6,.81),.52*lit);
        c=mix(c,vec3(.8,.912,1.),.095+.23*s(77.,182.,xyz.z));
        if(d>.35)c+=.15*draught;
    }else if(kind==2.){
        c=mix(ink,blue,.68*g);
        c=mix(c,mint,.86*band(u-.27,.05));
    }else if(kind==3.||kind==4.){
        c=texture(city,tx*.028+.5).rgb;
        c=mix(c,texture(spires,vec2(.14+.65*u,.12*v)).rgb,.34);
        if(kind==4.)c=mix(ink,blue,.23+.71*g);
        if(id>7.)c=mix(paper,vec3(.4,.72,1.),.38*v);
        c=mix(c,ink,.75*band(v-.85,.023));
        c=mix(c,tint,.77*band(v-.21,.013));
        c+=.30*band(v-.02,.012);
    }else{

        vec2 tc=vec2(abs(mod((u-.5)*6.8+1.1+.18*id,2.)-1.),v);
        vec3 speck=texture(sky,vec2(u,.22+.56*v)).rgb;
        float shadow=s(-.31,.45,sin(6.*u+.15*id+.072*f+v*.21));
        if(kind==5.||kind==9.){
            vec4 spans=kind==5.?texture(lattice,tc):texture(spires,tc);
            if((kind==5.&&v<.266)||spans.a<.53)discard;
            c=spans.rgb/max(.01,spans.a);
            c=mix(c*vec3(.68,.77,.97),c,shadow);
            if(id==7.)c=mix(ink,c,.22+.36*shadow);
        }else if(kind==8.){
            vec4 heap=texture(billow,st);
            if(heap.w<.26)discard;
            c=heap.rgb/max(.31,heap.w);
            c=mix(c*vec3(.73,.81,.96),c,.67+.32*sin(.21*id+.052*f+u*2.));
            c=mix(c,paper,.072+.19*shadow);
        }else{
            vec3 structure=texture(spires,vec2(tc.x*.82,.021+v*.121)).rgb;
            float gloss=s(.52,.75,sin(u*8.+id*2.-f*.089));
            if(kind==7.){
                c=mix(ink,mix(blue,speck,.22),.46+.24*shadow);
                c=mix(c,structure,.125);
                c=mix(c,mix(tint,paper,gloss),.91*band(v-.14,.041));
                c+=.42*band(v-.79,.016);
            }else{
                c=mix(paper,structure,.55+.38*shadow);
                if(kind==10.)c=mix(c,vec3(.067,.125,.327),.41);
                if(id==7.||id==12.)c=mix(ink,blue,.25+.4*speck.r);
                c=mix(c,ink,.64*band(v-.066,.032));
                c+=.49*gloss*band(v-.97,.025);
            }
        }
        if(kind!=8.)c*=1.-vec3(.33,.22,.12)*(1.-shadow);
    }
    pixel=vec4(max(c,.002),xyz.z);
}
