#version 330
in vec3 vert;
in vec2 coord;
in vec4 recipe;
uniform vec3 org,rt,up,fw,org1,rt1,up1,fw1;
uniform float lens,lens1,f;
out vec2 tc;
out vec3 motion;
out vec3 geo;
flat out vec4 plate;
vec3 move(vec3 v,float t) {
    int k=int(recipe.z+.5);
    float arrival=recipe.w;
    float x=t-arrival;
    if(k==2){ // Raised vanes hinge at their printed lower edge.
        v.y+=smoothstep(-14.,-2.,x)*2.8*(1.-coord.y);
    }else if(k==3){
        v.x+=1.25*sin(t*.11+arrival+coord.x*3.)*coord.y;
        v.y+=1.73*sin(t*.07+arrival+coord.y)*coord.y;
    }else if(k==4){
        v.y+=sin(v.z*.18+v.x*.13+t*.073)*.55;
    }else if(k==5){
        float t1=smoothstep(-3.,9.,x);
        v+=vec3(18.*sin(arrival*2.4),13.*cos(arrival*.46),-8.)*t1*coord.y;
    }else if(k==6){
        float t1=smoothstep(-9.,2.,x);
        v.xy+=t1*normalize(v.xy-vec2(18.,212.))*(5.+.87*length(v.xy-vec2(18.,212.)));
        v.z-=7.*t1;
    }else if(k==7){
        float t1=smoothstep(-1.,10.,x);
        float side=sign(v.x-35.);
        v.xyz+=vec3(side*(18.+14.*(1.-coord.y)),14.*(1.-coord.y),-12.)*t1;
    }else if(k==8){
        v.y+=1.55*sin(t*.128+7.*coord.x+arrival)*sin(3.14159*coord.x);
    }
    return v;
}
void main(){
    vec3 pt=move(vert,f);
    vec3 v=pt-org;
    vec3 q=move(vert,f-.35)-org1;
    vec2 asp=vec2(1.125,-2.);
    float z=dot(v,fw),d=dot(q,fw1);
    vec2 a=vec2(dot(v,rt),dot(v,up))*lens*asp;
    vec2 b=vec2(dot(q,rt1),dot(q,up1))*lens1*asp;
    gl_Position=vec4(a,z*1.00078-.208,z);
    tc=coord;plate=recipe;geo=pt;
    motion=vec3(b,d);
}
