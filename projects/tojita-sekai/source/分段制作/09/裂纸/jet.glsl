// Light trapped in the separated fibres. The same cut fibres pass on both sides of the lens.
float glint(float d,float r){
    float a=min(.014,max(.00035,.47*fwidth(d)));
    return ss(r+a,r-a,abs(d));
}
vec3 voidfield(vec2 p,vec3 ray){
    vec3 c=vec3(.0003,.00054,.0011);
    if(f<10925.||f>11061.)return c;
    float into=ss(10930.,10966.,f);
    float time=f-10968.;
    float cross0=ss(10947.,10997.,f);
    float inked=ss(11006.,11044.,f);
    vec2 path=vec2(.136,-.103)*ss(11016.,10978.,f)+vec2(-.068,.135)*ss(10992.,10959.,f);
    vec2 q=p-path;
    float r=length(q);
    float phi=atan(q.y,q.x);
    float twist=.18*sin(.055*time+.218);
    float step0=ss(10946.,10988.,f)*ss(11035.,11008.,f);
    vec3 azure=vec3(.017,.119,.81);
    vec3 pearl=vec3(.923,.989,1.);
    c+=vec3(.003,.021,.12)*step0*ss(.06,.63,r)*(.5+.42*sin(4.*phi-.02*time));
    for(int i=0;i<3;i++){
        float j=float(i);
        float speed=.079+.039*j;
        float L=log(max(.001,r));
        float wind=phi+.16*r-.095*cross0;
        float a=wind+twist+.054*j*L+.0013*time;
        float rough=.5+.5*sin(4.*a-.52*j-.032*time);
        float ether=ss(.19,.96,rough);
        float n=16.+13.*j;
        float id=floor(a*n);
        float rand=hash(vec2(id,j+9.2));
        float u=fract(a*n)-.21-.543*rand;
        float b=hash(vec2(id,3.17+j));
        float d=fract((L-speed*time+6.1*b)/5.32);
        float amp=ss(.0,.09,d)*ss(.75,.21,d)*ss(.023,.39,r);
        float signal=ss(.27,.86,b)*(.16+.84*ether);
        float w=.012+.147*pow(rand,2.)*amp+.004*j;
        float line=glint(u,w)+.45*glint(u-.19,.028);
        vec3 bleach=mix(azure,pearl,ss(.34,.91,rand+.17*j));
        c+=bleach*signal*line*amp*.96;
        c+=azure*.14*amp*ether*glint(u,.32);
    }
    // Six long tongues of exposed emulsion, all at different focal distances.
    for(int i=0;i<6;i++){
        float j=float(i);
        float a=float[6](.438,2.56,-.713,-2.68,1.328,-1.991)[i];
        float shift=float[6](10955.,10969.,10972.,10988.,10996.,11011.)[i];
        float v=f-shift;
        float pivot=exp(float[6](.147,.173,.121,.181,.149,.133)[i]*v);
        vec2 lens=rot(a+twist*(.43+.5*sin(j*1.84))+.03*ss(-4.,8.,v))*q;
        float x=lens.x;
        float y=lens.y-(.032+.04*sin(3.91*j))*pivot-(.159+.103*sin(j))*x*x+.064*x;
        float needle=(.008+.073*ss(.0,.76,x))*(.77+.32*cos(4.*j))*(.46+.54*ss(-9.,.0,v));
        float peak=x/pivot;
        float rise=ss(.036,.18+.087*sin(j*2.1),peak)*ss(1.93+.68*cos(2.*j),.46,peak);
        float h=ss(.0,.13,x)*ss(14.,5.,v)*ss(-16.,-6.,v)*rise;
        float k=y/max(.002,needle);
        float etch=lum(texture(Nebula,ping(vec2(peak*.33,.26*k+.145*j))).rgb);
        float whisk=glint(k,.57+etch*2.6)+.56*glint(k+.851,.097)+.73*glint(k-1.26,.177);
        float light=exp(-abs(k)*.37)*.463;
        c+=h*(mix(azure,white,ss(.0,.44,peak))*whisk+azure*light);
    }
    return c*into*(.84*ss(11059.,11003.,f)+.16*ss(11065.,11054.,f));
}
