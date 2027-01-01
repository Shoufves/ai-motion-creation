uniform sampler2D gobo,bounce;
float soft(vec2 p,vec2 size){
    vec2 d=p/size;
    return exp(-dot(d,d));
}
// The ridges follow the knuckles of Hold, in unmirrored drawing space.
// They are internal planes of light, not the perimeter of the alpha.
float slope(vec2 p,vec2 a,vec2 b,float r){
    vec2 v=b-a;
    float x=clamp(dot(p-a,v)/dot(v,v),0.,1.);
    vec2 d=(p-a-x*v)/r;
    return exp(-dot(d,d));
}
vec3 suede(vec2 g,vec4 src){
    vec2 p=g*vec2(1536.,1024.);
    vec3 dye=src.rgb/max(src.a,.001);
    vec3 ambient=texture(bounce,uv).rgb;
    float warm=smoothstep(.2,.94,ambient.r);
    float light=smoothstep(.23,.96,dot(ambient,vec3(.12,.61,.27)));
    float painted=smoothstep(.11,.23,dye.r);
    float satin=smoothstep(.183,.42,dye.g);
    float fingers=slope(p,vec2(258,124),vec2(417,233),34.)
        +.73*slope(p,vec2(437.,231.),vec2(619.,339.),36.)
        +.98*slope(p,vec2(190.,190.),vec2(316.,288.),37.)
        +.67*slope(p,vec2(309.,297.),vec2(503.,392.),33.)
        +.83*slope(p,vec2(194.,305.),vec2(353.,420.),34.)
        +.69*slope(p,vec2(347.,418.),vec2(502.,491.),29.)
        +.58*slope(p,vec2(262.,468.),vec2(421.,570.),32.);
    float thumb=slope(p,vec2(865.,164.),vec2(985.,347.),52.)
        +.68*soft(p-vec2(954.,465.),vec2(93.,124.));
    float palm=soft(p-vec2(687.,470.),vec2(204.,126.))
        +.62*soft(p-vec2(777.,600.),vec2(208.,69.));
    float wrist=.78*slope(p,vec2(1041.,623.),vec2(1382.,913.),103.)
        +.42*soft(p-vec2(929.,664.),vec2(68.,99.));
    float ridge=clamp(.81*fingers+.76*thumb+.47*palm+.65*wrist+.42*satin,0.,1.23);
    float turnup=clamp(.63*ridge+.31*painted+.29*satin,0.,1.);
    vec3 c=dye*vec3(.545,.574,.674)+vec3(.016,.027,.087);
    if(f>=9399.&&f<9432.){
        vec3 snow=texture(bounce,uv+vec2(.036,.17)).rgb;
        c+=vec3(.022,.047,.075)*(.51+.57*palm);
        c+=vec3(.129,.236,.366)*turnup*(.65+.51*light);
        c+=vec3(.038,.072,.098)*snow.b*(wrist+.61*thumb+.29*palm);
        c+=vec3(.063,.124,.18)*soft(p-vec2(604.,378.),vec2(201.,58.));
    }else if(f>=9432.&&f<9469.){
        vec3 leaflight=texture(gobo,uv).rgb;
        float sun=smoothstep(.48,.988,leaflight.g);
        c+=vec3(.038,.047,.119)*(.5+.52*turnup);
        c+=vec3(.252,.211,.131)*sun*(.22+.84*turnup+.162*palm+.32*satin);
        c+=vec3(.026,.052,.099)*turnup*(1.-sun);
        c+=vec3(.047,.036,.026)*satin*leaflight.r;
    }else if(f>=9469.&&f<9503.){
        vec3 gold=texture(bounce,uv+vec2(.173,-.076)).rgb;
        float flower=clamp(.34+gold.r+.32*(gold.r-gold.b)-.47*gold.g,.0,1.);
        float back=clamp(.44*thumb+.71*wrist+.87*satin+.24*turnup,0.,1.);
        c+=vec3(.095,.051,.075)*(.33+.53*palm+.34*turnup);
        c+=vec3(.224,.158,.115)*back*(.53+.5*warm);
        c+=vec3(.169,.099,.071)*flower*(.89*min(fingers,1.02)+.36*palm);
        c+=vec3(.096,.043,.054)*soft(p-vec2(444.,326.),vec2(286.,119.))*light;
    }else{
        c+=vec3(.018,.038,.067)+vec3(.091,.153,.252)*turnup*(.62+.56*light);
        c+=vec3(.086,.127,.154)*satin*light;
        if(f>=9503.){
            float r=soft(p-vec2(665.,484.),vec2(155.,111.));
            c+=vec3(.106,.018,.041)*r*(.67+.28*palm);
        }
    }
    return src.a*c;
}
