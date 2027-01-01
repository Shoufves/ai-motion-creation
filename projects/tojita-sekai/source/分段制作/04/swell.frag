#version 330
//common
in vec4 web;
in vec3 world;
in vec3 normal;
in vec3 stamp;
uniform vec4 map,wind,inkpot,comb;
uniform sampler2D town;
out vec4 color;
const vec3 ultramarine=vec3(.071,.182,.991);
const vec3 seafoam=vec3(.654,.999,.919);
const vec3 frost=vec3(.86,.928,1.);
const vec3 periwinkle=vec3(.38,.41,.992);
const vec3 carbon=vec3(.004,.026,.182);
float curve(float d,float w){return 1.-ramp(w,w+max(fwidth(d),.00032),abs(d));}
void main(){
    float u=web.x,v=web.y;
    float t=inkpot.x;
    float x=8.*u-4.-wind.x;
    float progress=inkpot.z;
    float shine=inkpot.y;
    vec2 uv=vec2(x*.145-.29*t,v*.26+.028*x);
    vec4 dry=texture(foil,uv);
    vec4 clay=texture(foil,vec2(.26*x-.073*t,1.39*v-.31*t)+dry.ab*.018);
    vec4 gold=texture(foil,vec2(.237*world.x-.041*t,.34*world.y-.026*t));
    vec2 peak=vec2(.47+.177*x-.038*t,.992-.86*v);
    float city0=texture(town,peak).r;
    float paint=texture(city,vec2(.52+.168*world.x,.59-.37*world.y)).r;
    float a=texture(litho,vec2(.53+.175*world.x,.91-.78*v+.031*x)).r;
    float dry0=.48*dry.r+.27*clay.a+.32*gold.b;
    float light=.31*dry0+.29*city0+.27*a+.16*paint;
    float turn=dot(normal,normalize(vec3(.21,.78,.61)));
    float sheet=abs(normal.z);
    float thread=sin(v*128.+7.*u+.59*dry.r);
    vec3 head=phase==2?rose:phase==3?periwinkle:sky;
    vec3 c=mix(carbon,ink,ramp(.13,.54,light));
    if(slab==0||slab==4){
        float h=v+.073*dry.g+.081*clay.b+.014*thread;
        float signet=(.14+.29*light+.051*turn+.41*h);
        c=mix(c,head,ramp(.45,.68,signet));
        c=mix(c,cold,ramp(.661,.88,signet));
        c=mix(c,seafoam,ramp(.741,.971,signet));
        c=mix(c,white,ramp(.798,.91,signet));
        c=mix(c,ink,.61*ramp(.38,.69,clay.b)*ramp(.41,.69,city0));
        if(h<.19)c=mix(carbon,ultramarine,ramp(.28,.73,dry0));
        if(h>.78&&sheet<.36)c=mix(white,mint,ramp(.18,.71,light));
        float shell=ramp(.35,.64,city0+.31*clay.r);
        float brittle=.31*gold.a+.44*dry.r+.23*paint+.18*clay.b;
        if(phase==1||phase==2){
            c=mix(ink,head,ramp(.28,.53,brittle));
            c=mix(c,white,ramp(.47,.51,brittle+.14*h));
            if(phase==1&&v<.43)c=mix(c,mint,.81*ramp(.49,.77,light));
            if(phase==2&&v<.43)c=mix(c,ink,.81*ramp(.49,.77,light));
        }
        if(phase==3){
            c=mix(carbon,sky,ramp(.073,.64,light));
            if(light>.52)c=rose;
            if(h>.709)c=mix(ultramarine,mint,shell);
        }
        if(phase==4){
            c=mix(ink,sky,ramp(.34,.52,dry0));
            if(h>.23)c=mix(steel,pearl,shell);
            if(h>.49)c=mix(c,white,ramp(.26,.78,light));
        }
        // Aerial channels seen bent into the wave itself. The negative of the keel is left unprinted.
        float atlas=pow(max(.0,x+.89),.65);
        float seam=v-.42-.074*x-.048*sin(x*3.93+t);
        float margin=atlas*.125*(.53+progress);
        float h0=abs(seam)-margin;
        float cap=.017*dry.g+.063*clay.r;
        if(x>-.894&&slab==0){
            vec3 core=mix(ink,sky,ramp(.33,.67,city0));
            if(h0<cap)c=core;
            if(h0<cap-.041)c=seam>.0?rose:mint;
            if(h0<-.039)c=mix(night,ink,shell);
            if(h0<-.062)c=mix(c,mix(white,pearl,light),ramp(.52,.76,city0+.19*clay.a));
            if(abs(seam)<.023*atlas)c=white;
            if(abs(h0-.049)<.006)c=white;
            if(abs(h0+.033)<.004)c=night;
        }
        if(v>.85+.11*clay.r)c=mix(white,seafoam,ramp(.41,.79,light));
        if(h>1.02)c=white;
        if(v>.983&&dry0<.41)discard;
        if(slab==4){
            c=mix(night,head,ramp(.29,.73,light));
            if(h>.881)c=mix(ink,cold,ramp(.61,.73,dry0));
            if(h>.969)c=mix(white,mint,ramp(.42,.79,paint));
            if(v>.931&&v>.882+.166*dry0)discard;
        }
        if(slab==0&&normal.z<-.25)c=mix(c,ultramarine,.28);
        c=mix(c,white,ramp(.74,1.,brittle+.19*h)*shine);
        if(f>=5373.&&f<5417.&&slab==0){
            float lit=ramp(5373.,5381.,f)*ramp(.1,.79,v);
            c=mix(c,white,.61*lit*ramp(.176,.64,light));
            if(f>=5395.){
                vec3 light0=mix(ink,sky,ramp(.13,.51,light));
                light0=mix(light0,seafoam,ramp(.4,.68,light));
                light0=mix(light0,white,ramp(.39,.81,light+.16*turn));
                c=mix(c,light0,.87*ramp(.52,.76,v));
                if(v>.94)c=white;
            }
        }
    }else if(slab==1){
        if(dry0<.28||abs(web.y-.41)<.038)discard;
        if(web.z>6.&&mod(web.z,3.)>.76&&f>=5373.)discard;
        c=mod(web.z,4.)<.6?mint:white;
        if(phase==1||phase==2)c=mod(web.z,4.)<.86?ultramarine:mint;
        if(mod(web.z,7.)<.5)c=carbon;
        if(mod(web.z,11.)<.9)c=rose;
    }else{
        c=mix(seafoam,white,ramp(.35,.73,dry0));
        if(v<.12&&slab==2)c=ink;
        if(web.w<.23)c=head;
        if(slab==2&&(web.w<.38||dry0<.25))discard;
        if(web.w<.12)c=mint;
        if(slab==3&&web.w<.063)c=ink;
    }
    color=vec4(c,1.);
}
