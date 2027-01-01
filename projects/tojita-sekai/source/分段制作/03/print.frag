// Five independently pivoted blades. In the registration pose the five
// cutouts share the coordinates of a flower from the station light.
vec3 registerPrint(vec3 C, vec2 p){
    if(f<4034.||f>4083.)return C;
    float swing=ss(4062.,4079.,f);
    float aligned=window(4043.,4053.,4066.,4072.,f);
    vec2 pixel=p/vec2(1600,900);
    vec2 c=hub;
    vec2 q=p-c;
    vec3 paper=texture(shell,.017+pixel*vec2(.528,.974)).rgb;
    vec3 dye=texture(stencil,vec2(.05+pixel.x*.721,.074+pixel.y*.688)).rgb;
    float advance=ss(4041.,4051.,f), fall=ss(4065.,4074.,f);
    float diagonal=dot(pixel,vec2(.576,.381))+.098;
    diagonal+=.138*length(vec2(pixel.x-.14,.74*pixel.y-.633))-.053;
    float dip=ss(diagonal+.02,diagonal-.02,fall*1.25)*ss(diagonal-.12,diagonal,advance*1.31);
    float edge=ss(.047,.0,abs(advance*1.31-diagonal));
    float value=lum(C);
    // The paint changes but the parallax carries on underneath. Hold out the
    // fastening itself: this is not a coloured circle placed over the picture.
    float cinch=ss(.094,.34,C.r-C.b)*ss(173.,130.,length(q));
    vec3 negative=mix(vec3(.748,.793,.867),ivory,ss(.14,.29,value));
    negative=mix(negative,vec3(.379,.504,.704),ss(.173,.086,value)*.81)*(.714+.29*paper);
    vec3 col=mix(C,negative,dip*(1.-cinch));
    col+=edge*.11;
    float s=(f-4054.);
    vec2 wrist=q-vec2(13.,143.-ss(4047.,4056.,f)*21.);
    vec2 uv=along(wrist,.037-.011*s)/vec2(1974.,842.)+vec2(.906,.554);
    uv.y+=ss(.46,.18,uv.x)*.039*sin(uv.x*6.-f*.274);
    float matte=texture(figure,uv).r*ss(1.002,.996,uv.x)*ss(-.004,.004,uv.x);
    vec3 ink=mix(midnight,cobalt,ss(.141,.879,pixel.y))*(.73+.33*paper);
    float cut=ss(.261,.609,matte)*ss(4046.,4052.,f)*ss(4070.,4065.,f);
    float shaft=ss(.31,.71,dye.r);
    col=mix(col,mix(ink,ink*1.62,shaft),cut);
    // Prepare the paper silhouette once in the character's local coordinates.
    float g=texture(around,uv).r*ss(.506,.804,uv.x);
    float dry=ss(.094,.691,g)*ss(.82,.91,uv.x)*window(4046.,4051.,4066.,4069.,f);
    col=mix(col,ivory*paper,dry);
    float depth=100.;
    float angle=-.279+.015*s-.922*swing;
    for(int i=0;i<5;i++){
        float j=float(i);
        float delay=i==0?5.:i==1?7.:i==2?3.:i==3?0.:9.;
        float a=ss(4033.+delay,4049.+delay*.677,f);
        float b=ss(4060.+delay*.921,4075.+.72*delay,f);
        if(a<.019||b>.985)continue;
        float phase=1.-a;
        float t=j*1.25663706-1.57079633;
        float bearing=t+angle+phase*.87*sin(4.7*j-1.5)-.577*b;
        vec2 off=along(q,bearing);
        // In local camera coordinates, intersect the eye ray with the tilted
        // reflector. The acute edge enters first at the front of the bank.
        float yaw=(phase*1.547+b*1.622)*((i%2==0)?1.:-1.)-.107*sin(j*2.+s*.148);
        float pitch=.493*phase-.328*b+.211*sin(j*2.+.77);
        float side=cos(yaw),rise=sin(yaw);
        float scale=.953+.124*cos(j*1.736)+.006*s;
        float travel=1.+phase*1.5+b*.7;
        float size=541.*scale*travel;
        vec3 U=vec3(cos(pitch),0.,sin(pitch));
        vec3 V=vec3(-rise*sin(pitch),side,rise*cos(pitch));
        vec3 N=cross(U,V);
        vec3 lensRay=vec3(off/1167.,1.);
        vec3 pivot=vec3(48.+phase*phase*1687.+b*b*1546.,phase*617.*sin(j*3.8)+b*383.*cos(j*1.87),1167.-phase*508.-b*513.+47.*sin(j*2.));
        float d=dot(pivot,N)/dot(lensRay,N);
        if(d<100.||d*.001>depth)continue;
        vec3 r=d*lensRay-pivot;
        vec2 local=vec2(dot(r,U),dot(r,V))/size;
        local.y+=.047*sin(local.x*pi)*sin(j*1.12+.36);
        if(local.x<0.||local.x>1.24||abs(local.y)>.648)continue;
        vec2 fl=along(local,-t);
        vec2 orig=(vec2(526.,544.)+fl*276.)/vec2(1672.,941.);
        vec3 pet=texture(petal,orig).rgb;
        float sideL=local.y+.699*local.x;
        float sideR=.699*local.x-local.y;
        float vein=min(sideL,sideR);
        if(vein<.003||pet.g<.218||pet.r<.612)continue;
        // Hand and face are apertures cut in this print, not extra decals.
        float faceGap=ss(.609,.584,uv.x)*ss(.511,.37,uv.y);
        float palmGap=ss(.846,.905,uv.x)*ss(.094,.056,abs(uv.y-.549));
        float bladeGap=max(faceGap,palmGap)*aligned;
        float inside=ss(.274,.447,pet.g)*(1.-bladeGap);
        depth=d*.001;
        vec2 aUV=pixel+vec2(sin(2.*j+.2)*.357+rise*.63,cos(j)*.154+phase*.54-.536*b);
        vec3 day=texture(azure,vec2(.517+.641*(aUV.x-.5),.084+.773*aUV.y)).rgb;
        vec3 back=texture(bay,vec2(.521+.654*(aUV.x-.5),.433-.302*aUV.y)).rgb;
        vec3 ridge=texture(stencil,clamp(vec2(.217+.706*(pixel.x-.15)+.21*rise,.219+pixel.y*.57+.22*rise+.081*sin(j)),.01,.87)).rgb;
        float h=ss(.54,.798,ridge.g);
        vec3 blue=mix(vec3(.034,.091,.302),cobalt,ss(.016,.833,lum(day)));
        vec3 silver=mix(blue,day,.42+.53*ss(.09,.777,lum(day)));
        silver=mix(silver,mix(blue,ridge,.796),ss(.129,.89,abs(rise)+.4));
        silver=mix(silver,back,ss(.26,.92,abs(rise))*.89);
        float signEdge=local.y+.249*local.x-.138;
        silver=mix(silver,silver*vec3(.54,.651,.726),ss(.0,.006,signEdge)*.59);
        float burn=ss(.119,.0,abs(local.y+.234*local.x-(.55-.072*s+.144*sin(j))));
        silver+=vec3(.314,.416,.45)*burn*burn;
        silver*=vec3(.946,.971,1.)*(.928+.106*pet);
        float dapple=ss(.656,.401,pet.g);
        float pink=ss(.51,.992,local.x)*.623*ss(.38,.94,pet.r);
        silver=mix(silver,pet,(.11+.69*ss(.38,.87,abs(rise)))*pink);
        float fillet=ss(.04,.012,vein)*ss(.34,.99,abs(rise));
        silver=mix(silver,ivory,fillet);
        float bicep=ss(.55,.61,uv.x)*ss(.223,.379,uv.y);
        float room=ss(.85,.894,uv.x)*ss(.091,.024,abs(uv.y-.549));
        float slant=ss(.085,.052,abs(uv.y-(.701-(uv.x-.713)*.861)));
        float coat=ss(.48,.53,uv.x)*max(slant,room);
        silver=mix(silver,ivory*paper,max(cut,coat*aligned));
        silver=mix(silver,ink,cut*bicep);
        col=mix(col,silver,inside);
    }
    if(cut>.0){
        // The reflected light changes direction at the palm, never through it.
        float bridge=ss(.56,.627,uv.x)*ss(.173,.308,uv.y);
        col=mix(col,ink*(.964+.441*shaft),bridge*cut);
    }
    return col;
}
out vec4 color;
void main(){
    vec2 u=gl_FragCoord.xy/wh;
    vec2 p=u*vec2(1600.,900.);
    vec3 c=texture(beauty,u).rgb;
    vec2 move=texture(flow,u).rg;
    float strength=ss(.0009,.012,length(move));
    vec3 sum=c;
    if(strength>.02){
        float w=1.;
        for(int j=-6;j<=6;j++){
            if(j==0)continue;
            float t=float(j)/12.;
            vec2 dest=u+move*t;
            vec2 v=texture(flow,dest).rg;
            float a=(1.-.69*abs(t))*ss(.062,.003,length(v-move));
            sum+=texture(beauty,dest).rgb*a;
            w+=a;
        }
        c=mix(c,sum/w,.925*strength);
    }
    float point=ss(.086,.0,abs(u.y-.491))*ss(.72,1.,lum(c));
    c+=point*vec3(.158,.123,.072);
    c=(c-.436)*1.062+.44;
    c+=vec3(.011,.007,.026);
    c=f<3994.?pressure(c,p):registerPrint(c,p);
    color=vec4(c,1.);
}
