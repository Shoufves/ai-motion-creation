#version 330
//ink
in vec3 material;
flat in vec3 palette;
out vec4 color;
void main(){
    float z=material.x, v=material.y, d=material.z;
    float o=palette.x, side=palette.y;
    if(d>62. || (o>1.5 && d>38.))discard;
    vec4 wood=texture(foil,vec2(.121*z+.22*side,.23*v+o*.3));
    float fleck=wood.g-.45;
    float seam=abs(v-.5);
    float t=.34*z+palette.z*2.417;
    float nick=.023*fleck;
    vec3 dye=side>.5?mint:vec3(.028,.758,.921);
    vec3 lake=mix(cobalt,ink,.43+.36*sin(.62*t+1.08*side));
    vec3 bright=mix(ice,silk,.073+.084*wood.r);
    vec3 c;
    if(o<.5){
        c=lake;
        if(v>.081+nick && v<.917+nick)c=bright;
        if(v>.13 && v<.183)c=dye;
        if(v>.47+.12*sin(.64*t)+nick && v<.85+nick)c=side<.5?cobalt:ink;
        if(v>.68+nick && v<.77-nick)c=side<.5?poppy:mint;
        if(v>.925)c=bright;
    }else if(o<1.5){
        c=side<.5?poppy:mint;
        if(v<.46)c=ice;
        if(v>.7)c=cobalt;
        if(side<.5&&v>.57&&fract(.76*z)<.53)c=midnight;
    }else if(o<2.5){
        c=bright;
        if(v>.18+nick&&v<.91)c=cobalt;
        if(v>.26+nick&&v<.65)c=side<.5?bright:dye;
        if(v>.67&&v<.79)c=midnight;
    }else if(o<3.5){
        c=side<.5?bright:mint;
        if(v>.67+nick)c=cobalt;
        if(v>.795)c=ice;
    }else if(o<4.5){
        c=bright;
        if(v>.49+.37*sin(t*.63)+nick)c=side<.5?cobalt:mint;
        if(v>.917)c=ink;
        if(v<.042)c=dye;
    }else if(o<5.5){
        c=side<.5?poppy:ice;
        if(v<.38)c=bright;
    }else{
        c=side<.5?mix(silk,ice,.78):mint;
        if(o>6.5)c=side<.5?ink:bright;
        if(v<.23)c=cobalt;
    }
    // Directional drybrush inside the enamel. Reserve the opposite face for
    // uninterrupted long strokes and the thin scale along the red rail.
    float brush=texture(foil,vec2(.134*z+.21*o,2.84*v+.166*side)).g;
    float wash=texture(cuttings,vec2(.49+.31*sin(z*.16+.3*o),.24+.52*v)).r;
    float fiber=.52*brush+.31*wash+.24*wood.r;
    float amount=1.-smoothstep(3.,17.,d);
    if(o<.5||o==2.||o==4.){
        float ridge=side<.5?.71:.23;
        float band=abs(v-ridge-.089*sin(.71*z+.74*o));
        float reach=.031+.122*smoothstep(.36,.68,fiber);
        float cover=1.-smoothstep(reach,reach+.019,band);
        vec3 opposite=c.g>.72?cobalt:ice;
        if(side<.5||o==4.){
            c=mix(c,opposite,amount*cover*.87*smoothstep(.43,.61,fiber));
        }
        float stripe=abs(v-.133-.072*(brush-.5));
        if(o==4.&&stripe<.043)c=ice;
        if(o==4.&&stripe>.066&&stripe<.093)c=ink;
    }
    if(o==5. && side<.5){
        float tick=fract(.81*z-.067*v+.08);
        if(v<.29)c=cobalt;
        if(v>.133&&v<.319&&tick>.45)c=bright;
        if(v>.76+.21*(fiber-.41))c=ice;
        if(v>.919)c=cobalt;
    }
    if(o==7.&&side<.5){
        if(v<.61+.19*fleck)c=cobalt;
        if(v<.27)c=bright;
    }
    c=mix(c,silk,.38*smoothstep(19.,59.,d));
    color=vec4(c+.053*fleck,1.);
}
