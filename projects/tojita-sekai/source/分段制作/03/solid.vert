in vec3 P,N;
in vec2 UV;
in float surface;
out vec3 W,nor;
out vec2 st;
flat out int material;
void main(){
    vec3 model=P;
    if(surface>29.){
        float fold=ss(3643.,3678.,f);
        model.y=mix(model.y,model.y*.733+.257,fold);
        model.z+=1.78*fold;
        model.x+=1.149*ss(3639.,3665.,f);
    }
    W=shipPass?origin+pose*model:P-vec3(0.,0.,miles);
    nor=shipPass?pose*N:N;
    material=int(surface+.1)%30;
    st=UV;
    if(material>=12&&material<=15){
        // A stroke is emitted at the nozzle. Retain bank history along the spent end.
        float z=UV.x;
        float m=float(material-12);
        float pulse=sin(f*.478+.55-3.14*z-m*2.);
        vec3 start=vec3(material==13?-.379:0.,P.y,P.z+z*(m<.5?14.:m<1.5?9.:m<2.5?7.:15.));
        vec3 dir=normalize(cross(rot[2]*0.+transpose(rot)*vec3(0,0,1),pose[2])+vec3(0.0001));
        float tailWidth=(.039+.051*max(0.,pulse)+.062*ss(.85,.0,z))*(1.-z*.951);
        float s=f-3994.;
        float dur=z*(m==0.?7.:m==3.?6.:4.);
        float tilt=sin(s*.057-.3)-.93*sin(s*.026+.57);
        W=origin+pose*mix(start,vec3(start.xy,P.z),vec3(1.,1.,.75+.184*pulse*ss(1.,0.,z)));
        W.xy+=vec2(-.246*tilt,.16*cos(s*.07))*z*z;
        W.xy+=.023*vec2(cos(f*.438-2.76*dur),sin(f*.36-.877*dur))*z;
        W+=dir*(UV.y*2.-1.)*tailWidth*(m<.5?1.22:.73);
    }
    vec3 p=W;
    if(flip)p.y*=-1.;
    vec3 v=rot*(p-eye);
    gl_Position=vec4((v.xy*lens.z+(lens.xy-vec2(800,450))*v.z)/vec2(800,450),v.z-.126,v.z);
}
