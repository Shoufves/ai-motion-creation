#version 330
//common
in vec3 pos,dir;
in vec4 detailIn;
out vec2 flatpos;
out vec3 W;
out vec3 normal;
out vec4 detail;
void main(){
    vec3 q=pos;
    // Ceramic tips bend downwind; the caissons are fixed.
    float wind=action.x*ramp(8.,-4.,pos.z-place.z);
    float k=ramp(1.,10.,pos.y);
    q.x+=wind*k*(.27-.026*pos.x);
    q.z+=wind*k*k*1.28;
    if(slab==2){
        q.y=-q.y;
        q.z+=.067*sin(q.x*4.6+q.y*8.+f*.54)*min(1.,abs(q.y));
        q.x+=.092*sin(q.y*14.+.4*f+q.z*3.);
    }
    W=q;
    normal=dir;
    detail=detailIn;
    flatpos=vec2(0.);
    gl_Position=project(q);
}
