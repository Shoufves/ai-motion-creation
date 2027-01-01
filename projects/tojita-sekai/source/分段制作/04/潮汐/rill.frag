#version 330
//ink
in vec4 v;
in vec3 face;
in float radius0;
uniform int ply;
uniform float hand;
out vec4 color;
void main(){
    float u=v.x,h=v.y,i=v.z,k=v.w;
    vec3 accent=hand<0.?cherry:mint;
    float t=crown.z;
    float off=radius0-aperture.z;
    vec3 c;
    if(ply==0){
        if(off<.087||u<.014||u>.998)discard;
        vec4 b=texture(brush,vec2(.93-u*.86,fract(h*.7+.041*t+face.x)));
        vec4 a=texture(paper,vec2(u-.34*t,h*1.3+i*.17));
        float line=.32*b.r+.14*a.b+.18*a.g+.21*b.a;
        c=tint(line,ink,indigo,mix(mist,accent,.64),snow);
        if(k<.0)c=mix(tint(.59*a.g+.37*b.r,indigo,accent,mist,snow),snow,.23);
        if(h>.91 || h<.047)c=ink;
        if(h>.942)c=accent;
        if(h>.971 || h<.03)c=snow;
        if(i>3.5 && h>.11)discard;
        if(i<.5 && h>.78)c=mix(c,snow,.72);
    }else if(ply==1){
        if(off<.012 || k<.025 || k>.98)discard;
        float c0=face.z-.44*face.x+.15*face.y;
        c=c0>.56?accent:face.y>.29?snow:mist;
    }else{
        if(k<.001||k>.998||off<.027)discard;
        vec4 a=texture(cliff,vec2(u*.72+.08*face.x,.73-h*.68));
        vec4 b=texture(paper,vec2(.67*u-.35*k,h));
        c=mix(indigo,ink,sp(.02,.46,h));
        if(a.a<.27&&h>.14)discard;
        c=mix(c,tint(a.r+.033,ink,indigo,accent,snow),a.a);
        if(h<.125)c=accent;
        if(h<.046)c=snow;
        if(h<.014)c=ink;
    }
    color=vec4(c,1.);
}
