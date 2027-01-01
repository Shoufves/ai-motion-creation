#version 330
uniform vec3 fw,up,rt;
uniform float lens,beat;
uniform sampler2D etch,skyplate,marble;
in vec2 uv;
layout(location=0) out vec4 col;
layout(location=1) out vec4 mv;
void main(){
    vec2 p=(uv-.5)*vec2(1.777778,-1.);
    vec3 ray=normalize(rt*p.x+up*p.y+fw*lens);
    vec2 a=.5+vec2(.457*ray.x,-.454*ray.z);
    vec3 c=texture(skyplate,a).rgb;
    float fibre=texture(marble,a*1.12+.13).g;
    vec3 sky=texture(etch,a).rgb;
    float n=.76*smoothstep(6.,10.,beat)*(1.-smoothstep(14.,19.,beat))+.89*smoothstep(19.,22.,beat)*(1.-smoothstep(25.,29.,beat));
    c=mix(c*.77+.229,sky,.22+.32*n);
    c=mix(c,vec3(.981,.974,.954),.62*(1.-n));
    c=mix(c,vec3(.021,.087,.342)+.62*vec3(.11,.36,.81)*sky.g+.09*vec3(fibre),n);
    col=vec4(c,1.);
    mv=vec4(uv,4000.,0.);
}
