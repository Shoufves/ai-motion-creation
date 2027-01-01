void main(){
    vec2 p=(gl_FragCoord.xy/full-.5)*vec2(1920.,1080.)/.619;
    p.x+=31.*h(8136.,8144.,F);
    float lod=clamp(log2(1920./full.x),.0,1.6);
    vec4 color=vec4(0.);
    for(int i=0;i<4;i++){
        vec2 q=vec2(i%2,i/2)-.5;
        color+=.25*title(p+q*(.81*1920./full.x));
    }
    result=color*(1.-h(551.,628.,length(p-vec2(31.,0.))));
}
