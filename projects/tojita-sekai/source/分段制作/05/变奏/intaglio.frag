#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 proofTime;
uniform sampler2D plate;
out vec4 color;
void main(){
    vec2 p=screen;
    float age=proofTime.x,k=proofTime.y,stamp=proofTime.z;
    float strength=age<1.?.46:age<2.?.12:age<3.?.029:0.;
    vec2 uv=p*vec2(.28125,-.5)+.5;
    vec4 paint0=texture(paint,p*.31);
    vec4 brush=texture(foil,uv*2.6);
    vec4 a=texture(plate,uv);
    if(a.a<.001)discard;
    vec3 rgb=a.rgb/a.a;
    float z=.46*brush.b+.23*paint0.b+.31*paint0.g;
    float dry=ss(.6,.81,z);
    bool puncture=rgb.g>.37&&rgb.g<.54&&rgb.b>.89;
    if(puncture){
        float v=pin(p,.227+.29*z);
        rgb=mix(milk,mix(Prussian,blue,z),v);
    }
    float l=dot(rgb,vec3(.21,.72,.07));
    vec3 grain=l>.88?lightroom(p):mix(rgb*.83,rgb*1.19,z);
    rgb=mix(rgb,grain,.76);
    float transfer=ss(.36,.77,brush.g*.73+paint0.r*.27);
    float a0=a.a*(1.-strength*(.16+.39*dry+.27*transfer));
    color=vec4(rgb*a0,a0);
}
