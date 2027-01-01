uniform sampler2D cliff,paint,baseplate,haze;
uniform vec4 camber,veer;
void main(){
    vec3 eye=normalize(W-place.xyz);
    vec3 air=skymap(eye);
    float reach=distance(W,place.xyz)*41./camber.z;
    float crest=normal.x;
    float rock=normal.y;
    float p=detail.x,u=detail.y,v=detail.z,side=detail.w;
    float q=.017*p+.074*side;
    vec4 first=texture(foil,vec2(.073*p+.49,u*.86+side*.31));
    vec4 cut=texture(foil,vec2(p*.036-.018*veer.x,u*3.63+.049*first.r));
    vec4 lace=texture(foil,vec2(.101*p+.27,u*7.44+.11*cut.a));
    vec3 chroma=side>0.?mint:rose;
    float weight=first.a*.23+.43*first.g+.31*cut.r+.19*lace.b;
    float dust=first.b*.33+cut.b*.44+lace.g*.36;
    vec3 c;
    float fog=ramp(36.,131.,reach);
    if(slab==1){
        vec2 uv=vec2(.68+.013*p,.975-.82*u+.073*first.a);
        float bridge=texture(cliff,uv).r;
        float cliff0=texture(baseplate,vec2(uv.x*.87,.43+u*.79+.11*rock)).r;
        float shelf=cliff0*.39+.41*bridge+.28*dust+.16*lace.r;
        float root=u+.031*(weight-.56);
        float shore=root+.125*sin(.073*p+1.67*side+.41*veer.y)+.021*rock;
        float grey=.62*weight+.33*dust+.23*cliff0;
        vec3 sea=mix(ink,sky,ramp(.23,.66,grey));
        sea=mix(sea,cold,ramp(.61,.87,grey));
        sea=mix(sea,white,ramp(.74,.91,grey+.055*first.r));
        vec3 reef=mix(night,ink,ramp(.22,.54,shelf));
        reef=mix(reef,sky,ramp(.47,.76,shelf));
        reef=mix(reef,pearl,ramp(.71,.86,shelf));
        c=mix(sea,reef,ramp(.29,.65,shore));
        if(abs(shore-.474)<.11)c=mix(ink,chroma,ramp(.5,.79,grey));
        if(abs(shore-.432)<.027&&dust>.273)c=mix(chroma,white,ramp(.36,.63,dust));
        if(abs(shore-.368)<.014)c=white;
        if(abs(shore-.661)<.016)c=mix(white,chroma,cut.r);
        float printEdge=root+.06*rock;
        if(printEdge>.73)c=mix(reef,white,ramp(.37,.93,shelf+.15*weight));
        if(printEdge>.836)c=mix(ink,chroma,ramp(.22,.64,shelf));
        if(printEdge>.901)c=mix(white,pearl,ramp(.29,.91,grey));
        if(veer.w>.5){
            // The far fold catches the note before the nearer crests spring into strings.
            float cant=u+.115*sin(p*.053-.51*veer.y)+.031*crest+.021*(lace.r-.51);
            float fret=.46+.096*sin(.045*p-.5*side)+.21*rock;
            vec3 glaze=mix(steel,pearl,ramp(.39,.79,shelf));
            vec3 silver=mix(glaze,white,ramp(.38,.73,weight+.31*dust));
            c=mix(sea,glaze,ramp(.14,.64,cant));
            float d=cant-fret;
            if(d>.0)c=mix(ink,glaze,ramp(.18,.72,grey));
            if(d>.09&&d<.19+.14*crest)c=mix(silver,side>0.?mint:rose,.47*cut.a);
            if(abs(d-.09)<.017||abs(d-.28)<.023)c=silver;
            if(cant>.82)c=mix(silver,white,.4);
            if(cant>.89&&cant<.94)c=mix(sky,pearl,weight);
            if(phase==1)c=mix(ink,steel,.71*ramp(.25,.93,c.g));
            if(phase==3)c=mix(steel,silver,ramp(.17,.79,c.g));
            fog=max(fog,.16+.18*crest);
        }else if(phase>0){
            float l=dot(c,vec3(.24,.62,.14));
            vec3 tone=phase==2?rose:sky;
            c=mix(night,tone,ramp(.11,.42,l));
            if(l>.56)c=phase==1?cold:pearl;
            if(l>.73)c=white;
            if(printEdge>.912)c=night;
        }
        vec3 undercolor=air;
        if(eye.y<-.0001)undercolor=tide(place.xyz-eye*place.y/eye.y,eye);
        if(veer.w>.5&&phase==1){undercolor=mix(undercolor,ink,.64);air=mix(air,ink,.64);}
        if(veer.w>.5&&phase==3){undercolor=mix(undercolor,pearl,.27);air=mix(air,pearl,.27);}
        c=mix(undercolor,c,ramp(.018,.243,u));
        fog*=ramp(.0,.25,u);
        if(veer.w>.5){
            float extent=ramp(.0,.115,min(flatpos.x,1.-flatpos.x));
            air=mix(undercolor,air,ramp(-.075,.0,eye.y));
            c=mix(undercolor,c,extent);
            fog*=extent;
        }
    }else if(slab==2){
        vec4 img=texture(paint,vec2(.17+.009*p+.26*side,1.-v));
        if(img.a<.43)discard;
        c=mix(ink,steel,ramp(.12,.42,img.r));
        c=mix(c,white,ramp(.34,.69,img.g));
        if(v<.23)c=mix(chroma,c,.63);
        if(phase==2)c=mix(night,rose,img.g);
    }else{
        vec4 img=texture(haze,vec2(.17+.018*p+.26*side,1.-v));
        if(img.a<.62||img.r<.22+.32*first.r)discard;
        c=mix(pearl,white,ramp(.39,.63,img.r));
    }
    color=vec4(mix(c,air,.12+.88*fog),1.);
}
