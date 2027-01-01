#version 330
//common
layout(location=0)in vec2 st;
out vec4 mark;
out vec3 position;
void main(){
    float age=action.x, side=action.y, size=action.z, open=action.w;
    float u=st.x,v=st.y;
    float turn=1.89*u-.24+.095*side+.026*age;
    vec4 brush=textureLod(foil,vec2(1.23*u+.11*side+float(slab)*.36,.62*v-.017*age),3.);
    float shape=sin(3.14159*u);
    float edge=shape*shape*(.88+.19*sin(6.7*u+side)+.13*brush.r);
    float reach=.65+open*1.51+.167*age+2.83*u*open;
    float lift=4.22*size*open*edge;
    float a=1.92*v;
    float r=reach+size*(.19+1.05*shape)*sin(a)+lift*v*v*(.41+.49*u);
    float y=.022+lift*(1.-cos(a))*(.73+.13*sin(6.*u+side)+.14*brush.g);
    y+=size*(.29*brush.g+.24*brush.a-.21)*shape*(.41+v);
    float bow=slab>=5?.26:.51;
    float roll=lift*v*v*(.27+.43*u);
    position=vec3(-.29+side*(r*sin(turn)+roll),y,-.13-r*cos(turn)*bow+roll*.67);
    // The fast drum roll rakes the reflection, not the whole horizon.
    if(slab>=5){
        float ripple=.92+.49*age+.38*u+1.43*u*u;
        float fan=.24+u*(1.01+age*.31)+.7*v*shape;
        float jag=.018+.098*brush.g+.033*brush.a;
        float kick=sin(3.14159*v)*shape*open;
        float skim=kick*(.061+.061*float(slab-4)+jag)*ramp(4.,1.64,ripple);
        position=vec3(.11*age+side*fan,size*skim*3.7+.009*brush.a,
                      -ripple+.42*v-.31*shape+jag);
    }
    mark=vec4(u,v,edge,size);
    gl_Position=project(position);
}
