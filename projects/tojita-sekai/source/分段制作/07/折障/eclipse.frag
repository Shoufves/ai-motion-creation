uniform sampler2D photo,back;
uniform vec2 origin;
uniform float turn0;
uniform float width;
void main(){
    vec2 q=turn(-turn0)*(pos()-origin);
    vec3 c=texture(photo,st).rgb;
    float theta=atan(q.x,q.y);
    float d=abs(theta)-width;
    if(d<.0)c=texture(back,st).rgb;
    else if(d<.083){
        float e=dot(c,vec3(.3,.57,.13));
        c=mix(ink,ivory,smoothstep(.32,.48,e));
        if(d<.018)c=mix(rose,aqua,step(theta,0.));
    }
    color=vec4(c,1.);
}
