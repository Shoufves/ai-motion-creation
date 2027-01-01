#version 330
in vec2 local;
in vec3 intercept;
flat in vec4 paint;
uniform float f;
uniform sampler2D city,profile,folio,tide,spires;
out vec4 pixel;
const vec3 ink=vec3(.018,.064,.227),lapis=vec3(.031,.17,.617),sea=vec3(.13,.79,.902);
const vec3 rose=vec3(1.,.158,.404),paper=vec3(.983,.981,.949);
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float stroke(float x,float w){return 1.-smoothstep(w,w+max(.001,fwidth(x)),abs(x));}
void main(){
    float j=paint.y;
    float i=floor(j);
    float idx=floor(19.3*j+1.);
    if(paint.a<.026)discard;
    float kind=paint.x;
    vec2 uv=.5+turn(j*4.23)*(local-.5)*vec2(.19,.48);
    vec3 light=texture(tide,uv).rgb;
    vec3 image=texture(city,.5+turn(j*4.3)*vec2(.36,.27)*(local-.5)+.119*vec2(cos(j*5.),sin(j*5.))).rgb;
    float positive=step(.5,mod(idx,2.));
    float threshold=dot(image,vec3(.33,.48,.19));
    vec3 dye=mod(idx,3.)<.5?rose:sea;
    vec3 col=mix(ink,lapis,.47*light.r+.54*threshold);
    float cover=smoothstep(.43,.58,threshold+.08*light.r);
    vec3 citylight=mix(ink,mix(paper,sea,.25),mix(cover,1.-cover,positive));
    float slot=local.y+.12*local.x;
    if(i<.8){
        vec2 eyeUV=(vec2(787.,425.)+turn(.31*j)*(local-.5)*vec2(142.,113.))/vec2(1672.,941.);
        vec3 face=texture(profile,eyeUV).rgb;
        col=mix(ink,mix(lapis,paper,smoothstep(.29,.75,face.g)),.96);
        if(idx>1.)col=mix(col,citylight,.54);
    }else if(i<2.||i>=3.5){
        col=mix(citylight,light,.19);
    }else{
        col=mix(ink,mix(paper,dye,.37),smoothstep(.15,.88,light.r));
    }
    if(kind==1.)col=mix(ink,mix(dye,paper,.67),.13+.86*cover);
    if(kind==2.)col=mix(dye,paper,positive*.83);
    if(kind==0.&&mod(idx,4.)<1.5)col=mix(paper,sea,.18*smoothstep(.12,.46,light.g));
    if(kind==0.&&mod(idx,5.)>=3.)col=mix(ink,lapis,.32*cover);
    if(kind==0.){
        int glyph=4+int(mod(idx,2.));
        if(f>9850.)glyph=14+int(mod(idx,2.));
        vec2 st=(local-.5)*vec2(1.66,.96)+.5;
        vec2 map=vec2(glyph%8,glyph/8);
        float text=texture(folio,(map+clamp(st,.001,.999))*vec2(.125,.25)).r;
        if(abs(st.x-.5)<.5&&mod(idx,3.)<2.1)col=mix(col,mix(dye,ink,mod(idx,4.)<1.5?1.:0.),.96*text);
        float crack=stroke(slot-.16,.012)+stroke(slot-.21,.006);
        col=mix(col,positive>.5?ink:paper,min(1.,crack));
    }
    vec4 serration=texture(spires,vec2(local.x,local.y*.41));
    float shade=step(.76,sin(j*32.));
    col=mix(col,mix(ink,paper,serration.g),shade*serration.a*.65);
    if(paint.z>0.)col=mix(ink,dye,.68+.31*local.y);
    if(local.y>.96)col=mix(col,dye,.79);
    pixel=vec4(col,paint.a);
}
