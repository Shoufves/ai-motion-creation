uniform vec4 camber,veer;
uniform float side;
float river(float s,float j){
    float k=veer.x;
    float x=s-k;
    return .69+.36*sin(.041*x+.76*j+.51)+.17*cos(.092*x-j+.23*veer.y);
}
float curlAngle(float s,float j){
    float b=j<0.?camber.x:camber.y;
    return b*clamp(river(s,j),.13,1.18);
}
vec3 gridPoint(float x,float y,float shore,float j){
    if(veer.z>.5)return vec3(j*shore,y,x);
    return vec3(-x,y,j*shore);
}
vec3 curlBase(vec3 p,float ridge){
    float station=veer.z>.5?p.z:-p.x;
    float water=veer.z>.5?p.x:p.z;
    float j=water<0.?-1.:1.;
    float fraction=max(.0,abs(water)-camber.w)/camber.z;
    float angle=curlAngle(station,j);
    float theta=angle*min(fraction,1.);
    float tip=max(.0,fraction-1.)*camber.z;
    float r=camber.z/max(.001,angle);
    float breadth=camber.w+r*sin(theta)+tip*cos(theta);
    float ht=(1.-cos(theta))*r+tip*sin(theta);
    if(fraction<=0.)return p;
    float jolt=.5+.5*sin(.166*station+.135*veer.x+j);
    float lift=camber.z*(.026+.04*jolt)*ramp(.0,.94,fraction);
    float change=.91+.12*jolt;
    float dx=station+(.11*camber.z*j*sin(.078*station+.43*veer.y)+.18*camber.z)*ramp(.17,1.,fraction);
    float bendHeight=p.y*ridge;
    return gridPoint(dx,ht*change+lift+cos(theta)*bendHeight,breadth-bendHeight*sin(theta),j);
}
