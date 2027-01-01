#version 330
layout(location=0) in vec2 st;
uniform int kind;
uniform mat4 m;
uniform vec4 a,b;
uniform float aspect;
uniform float frame;
out vec2 uv;
out vec3 p;
out vec3 point;
const float pi=3.14159265;
void main(){
    float u=st.x*2.-1., t=st.y;
    float w=u, h=t*2.-1.;
    uv=vec2(st.x,1.-t);
    vec3 q=vec3(w,h,0.);
    if(kind==1){
        // A fluted, cupped perianth. Roll the tips over, not just the outline.
        float k=a.w;
        float spread=(.086+.93*pow(max(sin(t*2.54),0.),.83))*(1.-.36*pow(t,10.));
        float cx=u*spread*a.y;
        float f=a.z*(1.-.68*t)+b.x*t*t;
        float rip=sin(u*10.+k+t*3.)+.33*sin(u*26.+3.*k+t*5.);
        float z=(.070*u*u+.035*rip+.14*u)*(.13+t*.77);
        q=vec3(cx+.06*t*t*sin(5.*k),.033+a.x*t*cos(f)-.135*u*u*t*t,a.x*t*sin(f)+z+b.y);
    } else if(kind==2) {
        float k=a.w;
        float r=a.y*t+.11*t*t*t+.043*sin(t*3.14159+k)*t;
        float x=.057*u*b.y+.13*r*sin(k+3.*t)+.04*cos(k+t*5.)*t;
        q=vec3(x,.02+r,a.x*t+a.z*t*t+b.x);
    } else if(kind==3) {
        // Folded sheets made from the coast, parameterized in arc length.
        float t=st.x;
        float theta=a.x+t*a.y;
        float r=a.z+(st.y-.5)*a.w;
        q=vec3(r*cos(theta),r*sin(theta),b.x*t+b.y*h+b.z*sin(theta*2.+b.w));
    } else if(kind==4) {
        q=vec3(u,h,0.);
        float v=t*a.x;
        float k=a.w;
        float turn=a.y+sin(v*1.8+k)*.11;
        q=vec3(u*a.z, v*cos(turn)+b.x*u,v*sin(turn)+b.y*u+b.z*sin(u*2.6+k)+b.w*v*v);
    } else if(kind==5){
        float t=st.x;
        float r=a.z,a0=a.x,a1=a0+a.y;
        float theta=a0+t*a.y;
        q=vec3(r*sin(theta),h*a.w+b.x*t+b.y*pow(t,2.),r*(cos(theta)-1.)+b.z*h+b.w*h*h);
    } else if(kind==6){
        // A tidal ribbon with a raised inner edge and a recessed channel.
        float x=st.x,ang=a.x+x*a.y;
        float r=a.z*(1.-.69*cos(x*3.14159)) + a.w*h*pow(sin(x*3.13+.004),.58);
        q=vec3(r*cos(ang),r*sin(ang),b.x*(x-.5)+b.y*h+.23*sin(1.93*ang+b.w)+b.z*(1.-h*h));
    } else if(kind==7){
        // Oblique folded city: theta is an azimuth, the building tops face inward.
        float x=st.x;
        float theta=a.x+a.y*x;
        float r=a.z+a.w*(1.-st.y);
        float z=b.x+b.y*x+b.z*sin(theta);
        q=vec3(r*cos(theta),r*sin(theta),z+(1.-st.y)*b.w);
    } else if(kind==8){
        // Long grazing sweep of the pier, distance increases along the arch.
        float t=st.x;
        float theta=a.x+t*a.y;
        float z=b.x+sin(theta)*a.z;
        q=vec3(b.y+a.z*cos(theta), b.z+a.w*h+b.w*t,z);
    } else if(kind==9){
        // Canted plates form one concave sky, with a hinge at the left rail.
        float lon=a.x+a.y*st.x;
        float lat=a.z+a.w*st.y;
        float r=b.x;
        vec3 body=vec3(r*sin(lon)*cos(lat),r*sin(lat),-r*cos(lon)*cos(lat));
        float rail=b.w<-.99?a.x+a.y:a.x;
        vec3 hinge=vec3(r*sin(rail)*cos(lat),r*sin(lat),-r*cos(rail)*cos(lat));
        float phi=b.y;
        vec3 rel=body-hinge;
        vec3 spun=vec3(cos(phi)*rel.x+sin(phi)*rel.z,rel.y,-sin(phi)*rel.x+cos(phi)*rel.z);
        q=hinge+spun;
        q.z+=b.z;
        if(b.w>=-.99)q+=b.w*normalize(body);
    } else if(kind==10){
        float z=t*a.x;
        q=vec3(u*a.y+a.z*z*z+b.x*z,z,h*h*a.w+b.y*u*u+b.z*sin(z)+b.w*u*t);
    } else if(kind==11){
        float tip=(1.-smoothstep(-.44,.19,u))*smoothstep(.15,.33,h);
        float spring=smoothstep(.49,.64,h);
        float wave=sin((frame-3744.)*.125+u*4.+1.53*spring);
        q.y+=tip*(.049+.13*wave);
        q.x+=tip*.032*cos((frame-3744.)*.18+h*6.);
    } else if(kind==12){
        // Developing cylinder: both printed sides have constant length along a fold.
        float lip=a.z+u*b.x;
        float r=a.w;
        float v=t*a.y;
        float phi=clamp((v-lip)/r,0.,b.z);
        float extension=max(v-lip-r*b.z,0.);
        float y=min(v,lip)+sin(phi)*r+extension*cos(phi);
        float z=(1.-cos(phi))*r+extension*sin(phi);
        q=vec3(u*a.x,b.y*y,z+b.w*u);
    } else if(kind==13){
        // The red joint at the base of the quay remains fixed while the spine folds over it.
        vec2 loc=vec2((st.x*2.*1.43-1.)*aspect,1.-uv.y*2.*1.58)-a.xy;
        vec2 rib=vec2(cos(a.z),sin(a.z));
        float r=dot(loc,rib),h=dot(loc,vec2(-rib.y,rib.x));
        float ang=a.w*(1.+b.x*h);
        float d=h*cos(ang);
        q=vec3(a.xy+rib*r+vec2(-rib.y,rib.x)*d,h*sin(ang));
    } else if(kind==14){
        // The far side of the coaming rises out of the deck, dipping under the two slides.
        float theta=st.x*6.283185;
        float C=cos(theta),S=sin(theta);
        float width=.65+.35*S-.22*cos(3.*theta);
        float R=a.x+width*(a.y*h+a.z)+.28*sin(2.*theta+.3);
        q=vec3(1.08*C*R,S*R*.79+.15*C,b.x-b.y*C+b.z*h+.19*sin(2.*theta)+b.w*S);
    }
    point=q;
    p=(m*vec4(q,1.)).xyz;
    float d=1.-p.z*.25;
    gl_Position=vec4(p.x/aspect,p.y,d*.97-.16,d);
}
