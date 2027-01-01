#version 330
uniform sampler2D pic,vel;
uniform float f,beat;
in vec2 uv;
out vec4 color;
float noise(vec2 a){return fract(52.982*fract(dot(a,vec2(.0671,.00584))));}
void main(){
    vec4 v=texture(vel,uv);
    vec3 c=texture(pic,uv).rgb;
    vec2 m=v.xy-uv;
    if(length(m)>.004 && v.w>.5){
        float angle=.19+.45*(1.-smoothstep(18.,62.,v.z));
        m*=angle*min(1.,.098/length(m));
        vec3 tot=c;float wt=1.;
        for(int j=-5;j<=5;j++){
            vec2 off=uv+.10*float(j)*m;
            float d=texture(vel,off).z;
            float a=clamp(1.-abs(v.z-d)/max(.13,v.z*.51),0.,1.);
            tot+=texture(pic,off).rgb*a;wt+=a;
        }
        c=mix(c,tot/wt,.27+.48*(1.-smoothstep(12.,61.,v.z)));
    }
    if(f<8296.){
        float d=max(0.,f-8282.64);
        vec2 q=(uv-.5)*vec2(1.777778,1.)-vec2(.071,-.031);
        q.y+=.203*q.x;
        q.x-=.033*d*d;
        float k=exp(-length(q*vec2(.58,1.))/.163)*(1.-smoothstep(8284.,8294.,f));
        c+=vec3(.37,.68,.976)*k;
        c+=vec3(.26,.43,.55)*k*exp(-abs(q.y)*130.);
        c+=vec3(.13,.38,.73)*k*exp(-abs(q.x)*51.)*max(0.,1.-d*.22);
        float d0=sqrt(abs(q.x)/.062)+sqrt(abs(q.y)/.089);
        c=mix(c,vec3(1.),(1.-smoothstep(.96,1.,d0))*(1.-smoothstep(8284.,8294.,f)));
    }
    // The field goes through the lens in the direction of the launch,
    // not a shake of the whole picture. Reopen the shutter for the downstroke.
    float k=floor(beat+.04);
    float q=fract(beat+.04);
    float accent=mod(k,4.);
    float strength=accent==0.?1.:accent==1.?.48:accent==2.?.79:.22;
    if(k<3.)strength=1.;
    if(k>=11.&&k<24.)strength*=.32;
    if(k>=24.)strength*=.73;
    float s=(1.-smoothstep(.057,.314,q))*smoothstep(8282.9,8283.96,f)*strength;
    if(s>.001){
        vec2 centre=.5+vec2(.036*cos(beat*.91),-.058*sin(beat*.52));
        vec2 pt=uv-centre;
        vec2 rel=pt*vec2(1.78,1.);
        vec2 path=pt*(.7-q*1.54)+vec2(pt.y,-pt.x)*.075*sin(.71*beat);
        vec3 tt=c;
        for(int j=1;j<=16;j++){
            vec2 u0=uv-path*(float(j)/16.)*(.38+.62*s);
            tt+=texture(pic,u0).rgb;
        }
        c=mix(c,tt/17.,s*.91*smoothstep(.038,.31,length(rel)));
    }
    float g=noise(gl_FragCoord.xy);
    color=vec4(clamp(c,0.,1.)+.023*(g-.5),1.);
}
