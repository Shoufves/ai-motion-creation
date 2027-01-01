uniform sampler2D pic;
uniform vec2 focus;
uniform vec4 drag;
uniform float split;
void main(){
    vec2 p=pos()-focus;
    float r=length(p);
    vec2 vel=p*drag.z+vec2(-p.y,p.x)*drag.w+drag.xy;
    vel*=smoothstep(.12,1.93,r);
    vec2 d=vel/(2.*A);
    vec3 c=texture(pic,st).rgb;
    if(length(d)>.0001) {
        vec3 v=vec3(0.);
        for(int i=0;i<11;i++){
            float x=(float(i)+noise1(gl_FragCoord.xy+f))/11.;
            v+=texture(pic,clamp(st+d*x,vec2(.001),vec2(.999))).rgb;
        }
        c=mix(c,v/11.,.74*smoothstep(.0,.016,length(d)));
    }
    vec2 q=(.7*normalize(p+vec2(.01))+vec2(.15,0.))*split*.002;
    c.rb=mix(c.rb,vec2(texture(pic,st-q).r,texture(pic,st+q).b),.48*smoothstep(.01,1.,split));
    float stipple=sin(dot(gl_FragCoord.xy,vec2(.81,.58)))*sin(dot(gl_FragCoord.xy,vec2(-.58,.81)));
    float w=dot(c,vec3(.22,.68,.1));
    float grain=noise1(gl_FragCoord.xy+mod(f,13.))-.5;
    c+=.036*grain+.036*stipple*(1.-abs(2.*w-1.));
    color=vec4(c,1.);
}
