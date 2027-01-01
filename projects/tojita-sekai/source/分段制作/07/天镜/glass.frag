#version 330
uniform sampler2D pic,vel;
uniform float f;
in vec2 uv;
out vec4 color;
float noise(vec2 a){return fract(52.982*fract(dot(a,vec2(.0671,.00584))));}
void main(){
    vec4 v=texture(vel,uv);
    vec3 c=texture(pic,uv).rgb;
    vec2 m=v.xy-uv;
    if(length(m)>.001 && v.w>.5){
        m*=min(1.,.069/length(m));
        vec3 tot=c;float wt=1.;
        for(int j=-5;j<=5;j++){
            vec2 off=uv+.10*float(j)*m;
            float d=texture(vel,off).z;
            float a=clamp(1.-abs(v.z-d)/max(.13,v.z*.51),0.,1.);
            tot+=texture(pic,off).rgb*a;wt+=a;
        }
        c=mix(c,tot/wt,.742);
    }
    if(f<8296.){
        float d=max(0.,f-8282.64);
        vec2 q=(uv-.5)*vec2(1.777778,1.)-vec2(.071,-.031);
        q.y+=.203*q.x;
        q.x-=.0127*d*d;
        float k=exp(-length(q*vec2(.58,1.))/.163)*(1.-smoothstep(8284.,8294.,f));
        c+=vec3(.37,.68,.976)*k;
        c+=vec3(.26,.43,.55)*k*exp(-abs(q.y)*130.);
        c+=vec3(.13,.38,.73)*k*exp(-abs(q.x)*51.)*max(0.,1.-d*.22);
        float d0=sqrt(abs(q.x)/.062)+sqrt(abs(q.y)/.089);
        c=mix(c,vec3(1.),(1.-smoothstep(.96,1.,d0))*(1.-smoothstep(8284.,8294.,f)));
    }
    float g=noise(gl_FragCoord.xy);
    color=vec4(clamp(c,0.,1.)+.023*(g-.5),1.);
}
