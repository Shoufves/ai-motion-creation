#version 330
//sky05
in vec2 screen;
uniform sampler2D negative;
uniform vec4 cam,ride,wave;
uniform int page;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    vec3 c=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    float n=floor(ride.w+.31);
    vec4 a=texture(paint,p*.43+.14*n);
    float l=dot(c,vec3(.26,.57,.17))+.076*(a.a-.48);
    float shape=p.y+.49*sin(p.x*1.68+n*.48)-.22*p.x+.071*(a.b-.46);
    float side=page==3?p.x-.21*sq(p.y):shape;
    float d=side-.52+.24*mod(n,5.);
    vec3 white=ice;
    vec3 black=blue;
    if(n>=3.)black=ink;
    vec3 print0=mix(black,white,ss(.49,.58,l));
    vec3 print1=mix(white,mix(rose,black,ss(.56,.62,l)),ss(.28,.41,l));
    vec3 alt=mix(white,blue,ss(.22,.47,l));
    if(page==2){
        c=print0;
        if(d>.04)c=print1;
        if(abs(d)<.041)c=mix(leaf,ink,ss(.52,.59,l));
        if(d<-.43)c=n>=2.?mix(rose,ink,ss(.37,.44,l)):alt;
        if(n>4.)c=mix(c,white,ss(.093,.016,abs(shape+.38)));
    }else{
        if(d<.05)c=n>=4.?print0:print1;
        if(abs(d)<.1)c=mix(leaf,ink,ss(.23,.31,l));
        if(d>.67)c=alt;
    }
    color=vec4(c+.043*(a.b-.5),1.);
}
