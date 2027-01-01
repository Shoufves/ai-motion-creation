#version 330
//common
layout(location=0)in vec2 st;
out vec3 W,normal;
out vec4 detail;
out vec2 flatpos;
void main(){
    float u=st.x, v=st.y;
    float q=veer.z>.5?place.z:-place.x;
    float unit=camber.z/41.;
    float station=q+(u-.5)*280.*unit;
    float a=v;
    float h=0.;
    float ice=.5+.5*sin(.081*station/unit+side*1.76+.21*veer.y);
    float cut=.5+.5*sin(.196*station/unit+side-.61*veer.y);
    float tide=curlAngle(station,side);
    if(slab==2){
        a=.96-.038*ice+.012*cut;
        h=unit*(v-.073)*(4.+8.27*ice+2.*cut);
    }else if(slab==3){
        a=.55+.19*ice-.068*cut;
        h=unit*(v-.18)*(3.6+7.11*cut);
    }else{
        vec4 wet=textureLod(foil,vec2(station*.043/unit+.19*side,.19*veer.y+v*2.6),3.);
        h=unit*ramp(.02,.91,v)*(wet.r*.41+wet.b*.76+.47*sin(.163*station+v*7.41)-.68);
        a=.955*v+.034*ice*v+.042*cut*v*v;
    }
    vec3 p=gridPoint(station,h,camber.w+a*camber.z,side);
    detail=vec4(station/unit,a,v,side);
    W=curlBase(p,1.);
    normal=vec3(ice,cut,tide);
    flatpos=st;
    gl_Position=project(W);
}
