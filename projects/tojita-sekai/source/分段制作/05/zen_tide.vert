#version 330
//ink
in vec2 st;
uniform vec4 phase;
out vec3 coord;
flat out vec3 line;

void main(){
    float i=floor(st.y*68.+.211),y=2.*(68.*st.y-i);
    float u=2.*st.x-1.;
    float n=i+phase.x*41.;
    float a=noise1(n+.09),b=noise1(n+15.1),c=noise1(n+1.12);
    float w=(.015+.16*pow(a,4.))*(1.+.61*cos(6.1*u+4.*b));
    float d=step(.91,b);
    float key=i/68.;
    float side=phase.z;
    float j=phase.y;
    float r=2.3+.25*phase.x+key*2.11+(y-.5)*w+1.68*pow(u,2.);
    r+=d*.49*y+.39*cos(3.8*u+key*2.6);
    float depth=17.2-23.8*j+1.44*sin(4.1*u)+2.16*cos(5.6*key+1.1*u)+u*7.2;
    float sweep=-.21-.64*phase.x+u*1.21+key*.66;
    vec2 p=spin(sweep)*vec2(r,0.);
    p.x*=side;
    p.y-=1.68*j;
    vec2 q=aim.xy*depth+1.36*spin(aim.z)*p;
    gl_Position=vec4(q/vec2(1.777778,1.),.998*depth-.12,depth);
    coord=vec3(u,y,depth);
    line=vec3(a,b,c);
}
