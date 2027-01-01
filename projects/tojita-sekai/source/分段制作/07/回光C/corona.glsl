// Diffraction on four different edges of the shell, never a filled star glyph.
vec3 corona(vec2 p,float t,float seed){
    vec2 axis=vec2(.071,-.032);
    vec2 xy=p-axis;
    float fire=smoothstep(8259.,8265.,t);
    float flash=exp(-max(0.,t-8265.)*.132)*fire;
    float r=length(xy);
    float light=.26*fire+.90*flash;
    vec3 frost=vec3(.80,.979,1.), blue=vec3(.054,.41,.98);
    vec3 k=blue*exp(-r*12.)*.52*light+vec3(.27,.72,1.)*exp(-r*67.)*1.05*light;
    k+=vec3(1.,.956,.881)*exp(-r*r*19340.)*fire*1.28;
    for(int j=0;j<4;j++){
        float i=float(j);
        float a=(j==0?-.202:j==1?.993:j==2?1.856:2.49)+.037*flash;
        vec2 e=vec2(cos(a),sin(a));
        vec2 d=vec2(dot(xy,e),dot(xy,vec2(-e.y,e.x)));
        float spread=(j==0?.22:j==1?.097:j==2?.152:.069)*(.8+.4*flash);
        float len=abs(d.x)/spread;
        float width=.00062+.00116*exp(-len*5.)+len*.00043;
        float spike=exp(-len*1.98);
        vec3 tint=d.x<0.?vec3(.99,.66,.69):vec3(.21,1.,.97);
        float ab=abs(d.y-.0019*len*sign(d.x));
        k+=light*spike*(tint*.56*exp(-ab/width)+frost*.97*exp(-abs(d.y)*.79/width));
        k+=.067*light*spike*blue*exp(-abs(d.y)/(.004+len*.008));
    }
    return k*(.94+.07*seed);
}
