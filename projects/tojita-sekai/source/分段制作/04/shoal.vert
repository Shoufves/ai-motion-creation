#version 330
//common
layout(location=0)in vec2 st;
uniform vec4 comb,crossing;
out vec3 W,normal;
out vec4 detail;
out vec2 flatpos;
void main(){
    // Outside the tidal reeds the same swell moves from bank to bank.
    float angle=(st.x-.5)*6.283185307;
    vec2 ray=vec2(sin(angle),cos(angle));
    float k=comb.w;
    float p=comb.z;
    float rt=ramp(-.13,.17,ray.x);
    float wind=mix(comb.x,comb.y,rt);
    float sail=.52+.39*sin(angle*3.-p*1.31+.43)+.13*cos(7.*angle+.79*p);
    float ledge=.52+.33*cos(angle*5.+.32-p*1.51)+.13*sin(13.*angle+1.53*p);
    float flank=.13+.87*ramp(.03,.89,abs(ray.x+.26*sin(p*.51)));
    float pressure=wind*(.13+.69*flank+.31*ledge)*(.43+.98*sail);
    float a=st.y;
    float v=slab==1?a:.811+.066*ledge;
    float width=(34.+11.*ledge+6.*sin(4.*angle))*k;
    float bend=clamp(.15+pressure*1.57,.1,2.13);
    float reach=width*sin(v*bend)/bend;
    float height=width*(1.-cos(v*bend))/bend;
    float sweep=angle*1.273;
    vec4 salt=textureLod(foil,vec2(sweep,v*.93+.103*p),3.);
    height+=k*v*v*(3.4*(salt.g-.39)+.7*sin(21.*angle+p)+.27*sin(73.*angle-.41*p));
    if(slab==2){
        float lift=k*(st.y-.055)*(8.+12.*sail+9.*ledge);
        height+=lift*cos(v*bend);
        reach-=lift*sin(v*bend);
    }
    vec2 xy=ray*(crossing.yz+reach);
    xy.y+=crossing.x;
    W=vec3(xy.x,height,xy.y);
    normal=vec3(sail,ledge,flank);
    detail=vec4(sweep,v,st.y,rt);
    flatpos=st;
    gl_Position=project(W);
}
