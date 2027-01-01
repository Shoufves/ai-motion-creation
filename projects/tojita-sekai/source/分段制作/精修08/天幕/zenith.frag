#version 330
//ink
in vec2 plane;
out vec4 color;
uniform vec4 rim,fold;
void main(){
    vec2 p=spin(-aim.z)*(plane-aim.xy);
    float ship=clock.x;
    float r=length(p);
    vec2 q=spin(-.29+.49*fold.x+.08*sin(.13*ship))*p;
    vec2 uv=vec2(.43,.47)+q*vec2(.208,.25)/(1.+.0017*ship);
    vec4 br=texture(foil,vec2(q.x*.33+.009*ship,q.y*2.12));
    float chalk=texture(cloud,uv+.017*br.r).r;
    float h=.98*q.y+.168+.29*cos(q.x*1.89+.033*ship)-.138*q.x*q.x;
    float grain=.41*chalk+.42*br.g+.35*br.r;
    vec3 sky=mix(ice,silk,.13+.38*grain);
    vec3 field=mix(ink,cobalt,.72+.31*grain);
    float shade=h+.229*(grain-.47);
    sky=mix(sky,field,smoothstep(-.23,.083,shade));
    sky=mix(sky,ice,.88*smoothstep(.49,.79,h-.089*grain));
    float wind=abs(h-.43+.18*q.x-.11*q.x*q.x);
    sky=mix(sky,ice,.72*(1.-smoothstep(.012,.041,wind)));
    sky=mix(sky,silk,.4*(1.-smoothstep(.13,.52,r)));
    float trace=q.y+.43-.31*sin(2.4*q.x+.041*ship);
    sky=mix(sky,mint,.86*(1.-smoothstep(.016,.023,abs(trace)))*smoothstep(.51,.87,r));
    sky=mix(sky,cobalt,.77*(1.-smoothstep(.003,.008,abs(trace+.066)))*smoothstep(.76,1.31,r));
    float deep=abs(length(q*vec2(1.03,1.06))- .41-.061*sin(.071*ship));
    sky=mix(sky,ice,.62*(1.-smoothstep(.002,.009,deep)));
    float slash=q.x-.17*q.y;
    float high=q.y+.214*sin(slash*2.81+.06*ship);
    for(int i=0;i<3;i++){
        float j=float(i);
        float sweep=high-.102*j+.155*cos(1.78*slash+.39*j+.13*ship);
        float dist=abs(sweep-(.071+.03*j)*slash*slash);
        float w=.007+.011*j+.006*sin(.7*j+2.37*slash);
        float tint=(1.-smoothstep(w-.002,w+.003,dist))*smoothstep(.33,.91,r);
        sky=mix(sky,ice,tint);
    }
    color=vec4(sky+.039*(br.r-.4),1.);
}
