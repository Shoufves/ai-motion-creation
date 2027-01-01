#version 330
//sky05
in vec2 st;
uniform vec4 stand;
uniform int cel;
out vec2 uv;
void main(){
    uv=st;
    vec2 p=st*vec2(1920.,1080.);
    if(cel>=3){
        // Static shortening of the foreground curl along the viewing axis.
        float k=ss(476.,754.,p.y);
        float mid=ss(594.,895.,p.x)*ss(1096.,905.,p.x);
        float rise=ss(640.,1100.,p.y)*ss(984.,1190.,p.x);
        p.y-=k*(53.+51.*mid)+68.*rise;
        p.x+=k*(68.*ss(834.,1031.,p.x)-46.*ss(908.,756.,p.x));
    }
    vec2 v=(p-vec2(960.,1080.))*stand.z+stand.xy;
    gl_Position=vec4(v.x/960.-1.,1.-v.y/540.,0.,1.);
}
