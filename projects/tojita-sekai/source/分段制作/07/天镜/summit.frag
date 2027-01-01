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
    float n=.74*smoothstep(6.,9.,beat)*(1.-smoothstep(23.,26.,beat))+.83*smoothstep(27.,29.,beat)*(1.-smoothstep(30.,33.,beat));
    c=mix(c*.77+.229,sky,.22+.32*n);
    c=mix(c,vec3(.981,.974,.954),.62*(1.-n));
    c=mix(c,vec3(.021,.087,.342)+.62*vec3(.11,.36,.81)*sky.g+.09*vec3(fibre),n);
    vec2 b=.5+vec2(.439*dot(ray,vec3(.32,.946,0)),.475*ray.z);
    vec3 cirrus=texture(etch,b).rgb;
    vec3 deep=mix(vec3(.006,.019,.126),vec3(.041,.129,.552),cirrus.g*.87+.126*fibre);
    deep+=vec3(.114,.237,.529)*pow(cirrus.g,3.);
    deep=mix(deep,vec3(.895,.93,.986),smoothstep(.14,.93,ray.z)*.84);
    float outer=smoothstep(10.,13.,beat)*(1.-smoothstep(21.5,24.1,beat));
    col=vec4(mix(c,deep,outer),1.);
    mv=vec4(uv,4000.,0.);
}
