#version 330
uniform vec3 camera,right,down,gaze;
uniform float s;
uniform vec3 origin,gu,gv,normal,bend;
uniform int mode,n;
uniform float f;
in vec2 xy;
out vec2 uv;
out float zEye;
void main(){
    uv=xy;
    vec2 ab=xy-.5;
    float dx=ab.x,dy=ab.y;
    float h=dx*2.*bend.y+bend.x*(4.*dx*dx-.4);
    if(mode==6||mode==9||mode==10){
        dy+=.78*dx*dx+.101*sin(dx*5.+.42);
        h+=.37*sin(dx*5.-.32)+.52*dy;
    }
    if(mode==7||mode==8){
        dy+=-.102*sin(dx*8.+.78);
        h+=-.66*dy+.52*cos(dx*4.-.43);
    }
    vec3 world=origin+dx*gu+dy*gv+h*normal;
    vec3 off=world-camera;
    zEye=dot(off,gaze);
    gl_Position=vec4(1.02375*dot(off,right),1.82*dot(off,down),zEye-.014,zEye);
}
