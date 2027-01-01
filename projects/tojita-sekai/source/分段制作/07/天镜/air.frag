#version 330
uniform sampler2DArray paint;
uniform float f;
uniform vec4 view;
in vec2 uv;
layout(location=0) out vec4 color;
layout(location=1) out vec4 mv;
void main(){
    float a=radians(view.z)*.57;
    vec2 at=mat2(cos(a),sin(a),-sin(a),cos(a))*((uv-.5)*vec2(1.,.67))*.76+.5;
    at+=vec2(.071*sin(view.x*.023),.099*cos(view.y*.03));
    vec3 sky=texture(paint,vec3(at,23)).rgb;
    vec3 cloud=texture(paint,vec3(.04+at*.85,1)).rgb;
    vec3 deep=mix(vec3(.008,.032,.158),vec3(.066,.35,.755),cloud.g);
    vec3 pal=mix(vec3(.12,.38,.954),vec3(1.,.977,.90),smoothstep(.01,.76,cloud.g));
    float night=smoothstep(8708.,8772.,f)*(1.-smoothstep(8861.,8902.,f));
    vec3 c=mix(mix(sky,pal,.72),deep,night);
    color=vec4(c,1.);mv=vec4(uv,164.,0.);
}
