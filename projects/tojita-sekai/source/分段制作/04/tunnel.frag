#version 330
//common
uniform vec4 hinge;
in vec2 uv;
in vec3 W;
in float flip;
out vec4 color;
void main(){
    float x=uv.x;
    float y=uv.y;
    vec3 N=normalize(cross(dFdx(W),dFdy(W)));
    vec3 eye=normalize(W-place.xyz);
    vec3 ray=reflect(eye,N);
    vec4 paper=texture(foil,vec2(x*.28,y*2.37));
    vec4 enamel=texture(art,vec2(.49+.49*ray.x,.5-.45*ray.y));
    float e=texture(litho,vec2(.5+.46*ray.z,.43-.36*ray.y)).r;
    float key=ray.y+.2*e+.08*paper.a;
    vec3 a=mix(night,ink,ramp(-.5,.2,key));
    a=mix(a,sky,ramp(-.06,.33,key));
    a=mix(a,white,ramp(.36,.51,key));
    a=mix(a,night,ramp(.72,.814,key));
    if(x<.08||x>.88)a=mix(night,steel,enamel.r);
    if(x<.012||x>.978||abs(x-.128)<.014)a=white;
    if(x>.29&&x<.76){
        a=mix(ink,white,pow(enamel.r,1.34));
        float t=fract(y*27.);
        if(t<.53&&y>.31&&y<.69&&x<.48)discard;
        if(t<.064)a=night;
    }
    if(y>.624&&y<.687)a=mix(berry,rose,e);
    if(phase==4)a=mix(ink,white,ramp(.57,.61,a.g));
    if(phase==5)a=mix(night,white,ramp(.21,.25,a.g));
    float stroke=ramp(-.22,.54,flip);
    a=mix(a,mix(rose,white,ramp(.11,.57,x)),stroke*.91);
    color=vec4(mix(a,sky,.72*ramp(8.,51.,length(W-place.xyz))),1.);
}
