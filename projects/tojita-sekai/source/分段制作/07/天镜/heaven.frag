#version 330
uniform sampler2D paint,foam;
uniform vec3 fw,up,rt;
uniform float lens,f;
in vec2 uv;
layout(location=0) out vec4 col;
layout(location=1) out vec4 mv;
void main(){
    vec2 p=(uv-.5)*vec2(1.777778,-1.);
    vec3 ray=normalize(rt*p.x+up*p.y+fw*lens);
    vec2 sky=vec2(.5+.46*ray.x,.51-.436*ray.z);
    vec3 a=texture(paint,sky).rgb;
    vec2 vault=.5+vec2(ray.x,ray.y)*.486;
    float crest=texture(foam,vault).g;
    vec3 high=texture(paint,vec2(.823-.175*ray.y,.49+.47*ray.x)).rgb;
    vec3 seam=mix(vec3(.012,.046,.167),vec3(.052,.346,.865),.23+.77*crest*crest);
    seam=mix(seam,seam*.46+high*.67,pow(high.r,2.));
    vec3 air=mix(vec3(.946,.983,1.),a,smoothstep(-.12,.31,ray.z));
    air=mix(vec3(.813,.912,.995),air,smoothstep(.02,.28,ray.z));
    col=vec4(mix(air,seam,smoothstep(.123,.61,ray.z)),1.);
    mv=vec4(uv,5000.,0.);
}
