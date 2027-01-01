in vec3 stock,world0;
uniform float side;
void main(){
    float s=uv.x,t=uv.y;
    float fibres=scatter(vec2(s*398.+17.*t,t*7.3))-.5;
    float length0=span(s,side);
    float x=(1.-t)*length0;
    float rag=.02+.031*fibres+.027*(scatter(vec2(s*39.,t*13.))-.5);
    if(x<rag-.01)discard;
    float d=t*length0-.164-.049*s;
    vec3 dye=imprint(stock.xy);
    float k=stock.z;
    float verso=ss(1.493,1.63,k);
    vec3 b=vec3(.988,.968,.92);
    float fuzz=scatter(vec2(t*24.+.6*s,234.*s));
    vec3 shade=mix(vec3(.243,.351,.648),vec3(.931,.986,1.),ss(1.53,3.035,k));
    vec3 fibre=mix(shade,b,.31+.36*ss(.064,.0,x))+.043*fibres+.022*fuzz;
    float light=clamp(.585+.413*cos(k-.084)+.12*max(.0,-world0.z),.4,1.);
    vec3 ink=mix(dye*light,dye*.91,.15);
    vec3 c=mix(ink,fibre,verso);
    float ring=ss(.006,.0005,abs(d));
    c=mix(c,white,.535*ring*ss(.46,.96,k));
    c=mix(c,china,ss(.01+rag+.011*fuzz,rag,x)*ss(.5,.86,t));
    c=mix(imprint(stock.xy),c,ss(.0,.033,t));
    c*=.788+.212*ss(.0,.203,t);
    c+=vec3(.036,.041,.051)*ss(.044,.0,abs(d-.128))*verso;
    pixel=vec4(c,1.);
}
