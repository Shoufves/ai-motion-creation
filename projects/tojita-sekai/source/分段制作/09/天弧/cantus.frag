uniform sampler2D View;

void mora(inout vec3 c,vec2 p,int id,vec2 center,float size,float start,float off,float slope,float side){
    float u=ss(start-1.,start+3.,f);
    float outp=ss(off,off+5.,f);
    if(u<=0.||outp>=1.)return;
    vec2 q=rot(slope)*(p-center);
    vec2 t=q/size;
    if(max(abs(t.x),abs(t.y))>.56)return;
    float ink=glyph(q,id,vec2(0.),size);
    float line=t.y+.27*t.x*side;
    if(id==17 || id==18)line=t.x-.31*t.y;
    float show=ss(-.056,.026,1.4*u-.689-line)*ss(-.056,.001,.707+line-1.32*outp);
    float w=min(size*.027,.004);
    float edge=0.;
    for(int i=0;i<8;i++){
        vec2 v=rot(PI*.25*float(i))*vec2(w,0.);
        edge=max(edge,glyph(q+v,id,vec2(0.),size));
    }
    // Warm glances of the reverse plate survive only on the receding edges of the serifs.
    float flash=ss(.163,.0,abs(1.4*u-.75-line))*ss(1.,.925,u);
    vec3 ivory=mix(white,vec3(.865,1.,.973),ss(.1,.38,t.y));
    vec3 shadow=vec3(.015,.044,.216);
    vec3 fg=side>0.?ivory:shadow;
    vec3 bg=side>0.?shadow:ivory;
    if(id==19||id==20||(id==16&&side<0.)){
        float dusk=ss(-.17,.17,(f-10877.4)*.419+1.2*p.x-.89*p.y);
        fg=mix(shadow,ivory,dusk);
        bg=mix(white,shadow,dusk);
    }
    float x=glyph(q+vec2(.95,-1.)*w*1.41,id,vec2(0.),size);
    c=mix(c,side>0.?rose:ice,show*x*.64*ss(.62,-.37,t.x)*ss(.1,.28,t.y+.22));
    c=mix(c,bg,edge*show*.93);
    c=mix(c,mix(fg,ice,flash),show*ink);
}
float pen(float dist,float halfwidth){
    float w=sz.x/W*.68;
    return ss(halfwidth+w,halfwidth-w,abs(dist));
}
float segment(vec2 p,vec2 a,vec2 b,float w,float opening){
    vec2 d=b-a;
    float h=clamp(dot(p-a,d)/dot(d,d),0.,1.);
    return pen(length(p-a-h*d),w*(1.-h*h))*ss(h-.045,h+.013,opening);
}
void main(){
    vec3 c=textureLod(View,uv,0.).rgb;
    vec2 p=(uv-.5)*sz;
    float k=ss(10776.,10817.,f);
    float u=ss(10805.,10817.,f), j=ss(10833.,10843.,f);
    float z=ss(10843.,10851.,f);
    float g=ss(10880.,10903.,f);
    float y=ss(10915.,10934.,f);
    vec2 loc=vec2(.635+.003*k+.073*j,-.28-.063*k);
    for(int i=0;i<5;i++){
        float n=float(i);
        vec2 pos=loc+vec2(.033*sin(.9*n+.3)*(.96-.31*k)-.005*n,(.114-.013*k)*n);
        float a=float[5](10714.,10732.,10749.,10765.,10781.)[i];
        int index=int[5](13,14,15,16,4)[i];
        float s=float[5](.128,.115,.14,.12,.114)[i];
        mora(c,p,index,pos,s,a,10834.+n*1.5,.0,1.);
    }
    vec2 first=vec2(.355+.046*j,-.091-.054*u);
    vec2 second=vec2(-.568-.027*g,-.203-.034*g);
    float stroke=segment(p,first-vec2(.057,-.097),first+vec2(-.061,.174),.0025,u);
    float chord=segment(p,first+vec2(.063,.102),first+vec2(.198,.116),.0025,u);
    float ring=segment(p,second+vec2(.066,.061),second+vec2(.188,.057),.0023,z);
    c=mix(c,ice,max(stroke,chord)*(1.-j));
    c=mix(c,night,ring*(1.-g));
    mora(c,p,17,first,.318,10806.,10836.,-.028,1.);
    mora(c,p,18,second,.294,10843.,10906.,.034,-1.);
    for(int i=0;i<3;i++){
        float n=float(i);
        vec2 pos=vec2(-.543+.017*n-.024*g,.006+.119*n-.034*g);
        int id=int[3](16,19,20)[i];
        float onset=float[3](10855.,10871.,10881.)[i];
        mora(c,p,id,pos,.135,onset,10909.+4.*n,.0,-1.);
    }
    pixel=vec4(c,1.);
}
