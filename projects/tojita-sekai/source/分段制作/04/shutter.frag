#version 330
in vec2 uv;
uniform sampler2D hold,foil,port;
uniform vec4 slope,focus;
uniform float f;
out vec4 color;
void main(){
    vec2 dir=(uv-focus.xy)*slope.z+vec2(.5625,1.)*slope.xy;
    dir+=vec2(.5625,-1.78)*(uv-focus.xy).yx*slope.w;
    vec3 c=texture(hold,uv).rgb;
    // One-sided sweep, retaining a sharp leading edge. No wraparound on the sensor.
    vec3 sum=vec3(0.);
    float weight=.01;
    for(int i=0;i<56;i++){
        float t=(float(i)+.5)/56.;
        vec2 p=uv-t*dir;
        float valid=step(.0001,min(min(p.x,p.y),1.-max(p.x,p.y)));
        float w=valid*(1.-t*.88);
        sum+=texture(hold,p).rgb*w;
        weight+=w;
    }
    c=mix(c,sum/weight,focus.z*smoothstep(.0002,.015,length(dir)));
    color=vec4(c,1.);
}
