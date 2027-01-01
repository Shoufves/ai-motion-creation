#version 330
uniform float t;
out vec3 ribbonUV;
flat out float group;
float s(float a,float b){return smoothstep(a,b,t);}
float h(float x){return fract(sin(x*182.1)*1425.112);}
vec2 cubic(vec2 a,vec2 b,vec2 c,vec2 d,float u){
    float v=1.-u;
    return v*v*(a*v+3.*u*b)+u*u*(3.*v*c+d*u);
}
void main(){
    float z=float(gl_InstanceID);
    float dir=gl_InstanceID%2==0?-1.:1.;
    float i=floor(z*.5);
    float k=h(i+77.*dir),m=h(z+321.),a=h(z+83.);
    int j=gl_VertexID%6;
    float u=(float(gl_VertexID/6)+(j==2||j==4||j==5?1.:0.))/136.;
    float side=j==1||j==3||j==5?1.:-1.;
    float fine=i>=12.?1.:0.;
    float angle=(i+.4)/21.;
    float blast=s(8222.+5.*m,8249.+6.*k);
    float back=s(8249.+9.*a,8277.+2.*k);
    float rear=clamp((t-8227.)/37.,0.,1.23);
    float drift=s(8176.,8215.);
    float late=sin(.071*(t-8189.)+m*5.34);
    float phase=s(8211.,8234.);
    float s0=rear*rear*(898.+97.*rear);
    float intake=s(8189.,8206.)*(1.-s(8207.,8226.));
    float envelope=s(8142.+i*.84,8173.+16.*m);
    vec2 anchor=vec2((110.+129.*k)*dir,-194.+182.*m+s0-14.*intake+76.*blast);
    vec2 flank=vec2((208.+111.*k+32.*late)*dir,-75.+84.*m+.62*s0-72.*phase);
    vec2 bow=vec2(dir*(185.+172.*k+late*37.),179.+183.*a-55.*intake+.11*s0);
    vec2 tip=vec2((361.-181.*m+66.*late)*dir,367.+392.*a);
    // The locks stream beyond their roots and lag the drop independently.
    vec2 thrown=vec2(dir*(166.+k*551.)+112.*late,-281.+191.*a-178.*k+57.*dir+1199.*back);
    vec2 high=vec2(dir*(354.+m*530.)-38.*late,-451.-188.*a+1521.*back);
    vec2 curl=vec2(dir*(6.+433.*k)-144.+180.*m,-206.+156.*late-666.*m+1933.*back);
    flank=mix(flank,thrown,blast);
    bow=mix(bow,high,blast);
    tip=mix(tip,curl,blast);
    float draw=s(8142.+.63*i,8183.+10.*m);
    vec2 bridge=vec2(dir*(176.+118.*k),-22.+61.*a);
    anchor=mix(bridge,anchor,draw);
    flank=mix(bridge+vec2(dir*63.,37.),flank,draw);
    bow=mix(bridge+vec2(dir*(24.+87.*m),86.),bow,draw);
    tip=mix(bridge+vec2(dir*67.,98.),tip,draw);
    if(z>=44.){
        // The occipital sheet turns over the crown; its tips stay behind in the lake.
        float l=(z-44.)/17.;
        float hook=s(8226.+m*8.,8246.+a*5.);
        float letgo=s(8247.+10.*k+6.*l,8268.+m*7.);
        float yaw=s(8235.,8255.);
        float root=147.*(l-.61);
        anchor=vec2(root+32.*sin(l*3.14),-224.+s0+39.*a+166.*blast);
        flank=vec2(root*3.+186.*hook+cos(l*6.3)*95.*hook,-325.+64.*k+.43*s0-243.*hook+542.*letgo);
        bow=vec2(root*4.8-149.+259.*yaw-93.*letgo,-403.-273.*a+1701.*letgo);
        tip=vec2(851.*(l-.29)-273.*hook+97.*k,-112.+m*256.-hook*(651.+318.*a)+1918.*letgo);
        flank=mix(anchor+vec2(-45.,22.),flank,hook);
        bow=mix(anchor+vec2(41.,63.),bow,hook);
        tip=mix(anchor,tip,hook);
        envelope=hook*(1.-.8*letgo);
    }
    vec2 p=cubic(anchor,flank,bow,tip,u);
    vec2 dp=normalize(cubic(anchor,flank,bow,tip,u+.001)-p);
    float width=mix((11.+44.*m)*(1.+blast*1.06),.85+2.4*k,fine)*pow(sin(max(.0002,u)*3.14157),.68)*envelope;
    if(z>=44.)width=(36.+69.*m)*pow(max(.0,sin(u*3.14159)),.58)*envelope;
    width*=1.+.25*sin(7.*u+z+4.*blast);
    p+=vec2(dp.y,-dp.x)*width*side;
    ribbonUV=vec3(u,side,envelope);
    group=z;
    gl_Position=vec4(p*vec2(1./960.,1./540.),.0,1.);
}
