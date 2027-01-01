// The two halves of the former sky split along the fault already visible above the eyelash.
uniform sampler2D Prior;
uniform vec3 loc,bx,by,bz;
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 ray=p.x*bx+p.y*by+.91*bz;
    vec2 q=(loc.xy+ray.xy*((21.-loc.z)/ray.z))*(.91/21.);
    vec3 first=texture(Prior,.5+q/sz).rgb;
    float reach=ss(.52,16.1,loc.z);
    float line=q.x+.585*q.y-.191;
    float edge=abs(line)-reach*(.443+.533*reach+.16*lum(first));
    float feather=max(.00081,.53*fwidth(edge));
    float cover=ss(-feather,feather,edge);
    float crack=ss(.0,.065,reach)*ss(.008+.003*reach,.0003,abs(edge+.002));
    vec3 trim=mix(rose,ice,step(.0,line));
    first=mix(first,trim,crack);
    pixel=vec4(first*cover,cover);
}
