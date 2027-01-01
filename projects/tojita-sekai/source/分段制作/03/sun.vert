in vec3 P;
in float surface;
void main(){
    vec3 model=P;
    if(surface>29.){
        float fold=ss(3643.,3678.,f);
        model.y=mix(model.y,model.y*.733+.257,fold);
        model.z+=1.78*fold;
        model.x+=1.149*ss(3639.,3665.,f);
    }
    vec3 Q=shadowCoord(shipPass?origin+pose*model:P-vec3(0,0,miles));
    gl_Position=vec4(Q*2.-1.,1.);
}
