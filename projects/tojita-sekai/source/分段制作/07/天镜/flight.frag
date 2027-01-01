#version 330
uniform sampler2D pic,vel;
uniform float f;
uniform vec3 lead[6];
in vec2 uv;
out vec4 color;
float sat(float x){return clamp(x,0.,1.);}
float star(vec2 q){return sqrt(abs(q.x))+sqrt(abs(q.y));}
float hash(vec2 a){return fract(52.982*fract(dot(a,vec2(.0671,.00584))));}
void main(){
    vec4 v=texture(vel,uv);
    vec3 c=texture(pic,uv).rgb;
    vec2 m=v.xy-uv;
    float l=length(m);
    if(l>.0008 && v.w>.05){
        m*=min(1.,.057/l);
        vec3 sum=c;float w=1.;
        for(int j=-4;j<=4;j++){
            vec2 q=uv+m*(float(j)*.115);
            float z=texture(vel,q).b;
            float a=sat(1.-abs(z-v.z)/max(v.z*.51,1.))*(1.-abs(float(j))*.099);
            sum+=a*texture(pic,q).rgb;w+=a;
        }
        c=mix(c,sum/w,.89);
    }
    vec2 p=(uv-.5)*vec2(1.77778,1.);
    if(f>8291. && f<8864.){
        float rise=smoothstep(8291.,8312.,f)*(1.-smoothstep(8857.,8864.,f));
        float open=smoothstep(8412.,8437.,f)*(1.-smoothstep(8490.,8525.,f));
        vec2 g=p-lead[0].xy;
        float distanceTo=length(g);
        float scale=.032+.006*cos(f*.068)+.055*open+.048*smoothstep(8828.,8845.,f);
        float ink=0.;
        float edge=0.;
        for(int i=0;i<5;i++){
            vec2 a=p-lead[i].xy,d=lead[i+1].xy-lead[i].xy;
            float u=clamp(dot(a,d)/max(.000001,dot(d,d)),0.,1.);
            float opacity=(1.-(float(i)+u)*.2);
            float z=mix(lead[i].z,lead[i+1].z,u);
            float h=length(a-u*d);
            float width=(.0027+open*.026)*opacity;
            float cover=smoothstep(z-.4,z+.2,v.z);
            ink=max(ink,(1.-smoothstep(width*.65,width+.001,h))*cover*opacity);
            edge=max(edge,(1.-smoothstep(.0001,.0019,abs(h-width-.003)))*cover*opacity);
        }
        c=mix(c,vec3(.01,.14,.49),rise*edge);
        c=mix(c,mix(vec3(.11,.97,.97),vec3(1.),ink),ink*rise);
        float k=smoothstep(lead[0].z-1.1,lead[0].z-.1,v.z)*rise;
        float outline=star(g/(scale*vec2(1.16,1.7)));
        c+=.59*exp(-distanceTo/scale*2.1)*vec3(.25,.73,1.)*k;
        c=mix(c,vec3(.044,.139,.387),k*(1.-smoothstep(1.07,1.16,outline)));
        c=mix(c,vec3(.90,1.,1.),k*(1.-smoothstep(.926,1.0,outline)));
        c+=vec3(.4,.64,.7)*k*exp(-distanceTo*96.);
    }
    if(f<8311.){
        vec2 q=p-vec2(.071,-.032)*(1.-smoothstep(8283.,8308.,f));
        float a=.202;
        q=mat2(cos(a),sin(a),-sin(a),cos(a))*q;
        float d=max(.0,f-8283.);
        float r=.058+.0041*d*d+.00041*d*d*d;
        float t=star(q/vec2(r,r*1.42));
        vec3 fil=vec3(.014,.043,.178)+.05*hash(floor(uv*440.));
        fil+=mix(vec3(.07,.71,1.),vec3(1.,.157,.364),step(.0,q.y))*exp(-abs(q.y)*109.);
        fil+=vec3(.39,.63,1.)*exp(-length(q)*10.);
        fil=mix(fil,vec3(1.),1.-smoothstep(.001,.0022,abs(q.y)));
        fil=mix(fil,vec3(.36,.75,1.),1.-smoothstep(.0,.03,abs(t-1.03)));
        fil=mix(fil,vec3(1.),1.-smoothstep(.0,.012,abs(t-1.)));
        c=mix(c,vec3(1.),smoothstep(.91,.982,t)*(1.-smoothstep(.985,.998,t)));
        c=mix(c,fil,smoothstep(.99,1.0,t));
    }
    c+=.026*(hash(gl_FragCoord.xy)-.5);
    color=vec4(c,1.);
}
