#version 330
//common
layout(location=0)in vec2 st;
uniform vec4 form,tune;
out vec3 W;
out vec4 D;
out float sheen;
out vec3 normal;
const float pi=3.14159265;
vec3 skin(vec2 uv,out vec4 dye,out float oscillation){
    // A moving keel throws off loops of water. u grows away from the keel, not in camera space.
    float u=uv.x;
    float v=uv.y;
    float row=form.x;
    float bank=form.y;
    float s=tune.x;
    float h=action.x;
    float flare=action.y;
    float a=u*pi;
    float t=a*.8+row*.53;
    float keel=action.z;
    float l=pow(u,.71);
    float p=1.-abs(1.-2.*u);
    float lift=pow(max(0.,sin(a)),.74)*(.19+1.21*u);
    float ref=.76+.17*sin(2.*a+row*.39+tune.z);
    float rise=lift*(.41+.69*ref);
    float crest=rise*(1.46+5.03*flare)*form.z;
    float phaseShift=.67*sin(1.32*row+.21*s);
    float wavelet=cos(1.75*a+.54*row-tune.z)*(.42+.49*flare);
    float bow=pow(v,1.35);
    float outward=1.6+3.4*flare;
    float z=bank*(.06+u*(form.w+3.75*l)+.71*lift);
    float x=keel+u*(11.+row*.44)+bow*(.24+.52*row)*lift;
    float y=.024+.06*u;
    vec4 mark=textureLod(foil,vec2(u*.72-.043*s+row*.14,v*.64),4.5);
    float foam=(mark.g-.48)*.19+(mark.b-.51)*.22;
    if(slab<=1){
        float tip=1.-bow;
        float deflect=(.6+.21*row)*lift;
        y+=crest*bow+.14*lift*v+wavelet*deflect*bow;
        z+=bank*(tip*lift*2.15+bow*bow*lift*(.33+.63*row)+sin(pi*v)*2.7*lift);
        x+=sin(v*3.78+row*.44)*lift*1.83+wavelet*bow*2.*lift;
        x+=u*phaseShift*.6;
        if(slab==1){
            y+=.05+lift*(.12+.11*mark.g);
            z+=bank*.08;
        }
        y+=foam*lift*(.25+v*.38);
    }else if(slab==2){
        // Leading-edge curls; their width and twist change independently of the membrane.
        float j=sin(.67*row);
        float span=(.18+sq(.42+.37*j))*lift;
        float arc=cos(4.5*u+row)*4.+s*.21*bank;
        x=keel+u*(8.63+row*.68)+1.63*rise*j;
        y=crest+wavelet*lift+span*(v-.5)*sin(arc)+1.04*lift*phaseShift+.24*foam;
        z=bank*(.084+u*form.w+3.51*pow(u,1.7)+lift*1.84+span*(v-.5)*cos(arc));
    }else if(slab==4){
        float theta=v*6.283185;
        float bulb=pow(max(.0,sin(pi*pow(u,.58))),.85)*(1.3-.51*u);
        vec3 porcelain=vec3(1.44*(u-.32)-.1*bulb*sin(theta),.2*(1.-u)+(.217*sin(theta)-.184)*bulb,
                            (.146*cos(theta)-.07*sin(theta))*bulb);
        porcelain.yz=rot(-31.+18.*sin(.751*s))*porcelain.yz;
        porcelain.xy=rot(-5.+6.*sin(.45*s))*porcelain.xy;
        x=keel-.38+porcelain.x;y=.252+porcelain.y;z=porcelain.z;
    }else{
        float n=floor(st.y*164.+.001);
        float local=fract(st.y*164.+.001);
        float j=fract(.618*n+.9*row);
        float m=fract(.017*s+n*.071+row*.36);
        float t0=fract(.126*s+sqrt(n+.1)*2.44);
        float dur=pow(m,.9);
        x=keel+1.6+12.3*j+.36*m+u*(.09+.46*t0*t0);
        z=bank*(.22+j*(form.w+3.7*j)+.76*sin(3.09*j)+2.41*m);
        y=.18+pow(max(0.,sin(3.14*j)),.7)*(1.23+4.64*flare)*form.z*1.3*m;
        y+=.66*sin(pi*dur)+u*(.05+.32*t0)+(local-.25)*(.009+.046*t0)*sin(a);
        y-=.27*sq(m);
    }
    if(action.w>0.){
        float flip=min(1.,action.w);
        vec2 side=rot(32.*flip*bank)*vec2(z,y);
        z=side.x;y=side.y;
    }
    // Ink glints follow the rolled lip on its own clock.
    dye=vec4(u,v,lift,foam);
    oscillation=wavelet;
    return vec3(x,y,z);
}
void main(){
    W=skin(st,D,sheen);
    normal=vec3(0.,1.,0.);
    if(slab!=3){
        vec4 tmp;float a;
        vec2 pt=clamp(st,vec2(.006),vec2(.994));
        vec2 step0=vec2(.006,0.);
        vec3 du=skin(pt+step0,tmp,a)-skin(pt-step0,tmp,a);
        vec3 dv=skin(pt+step0.yx,tmp,a)-skin(pt-step0.yx,tmp,a);
        normal=normalize(cross(du,dv));
    }
    gl_Position=project(W);
}
