#version 330
//sky05
uniform vec4 ride,wave,cam;
uniform sampler2D bolt,negative;
uniform int page;
in vec2 screen;
out vec4 color;
void main(){
    vec3 src=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    float n=floor(ride.w+.12);
    vec2 p=rot(.14+.27*wave.y)*screen;
    vec4 g=texture(paint,p*.28+.074*n);
    float l=dot(src,vec3(.25,.61,.14))+.071*(g.g-.41);
    vec3 c=src;
    if(page==8&&f<6615.){
        float x=p.x+.13*sin(2.51*p.y)+.082*g.g;
        float k=.65+.53*wave.x-1.09*wave.y;
        vec2 q=vec2(.52,.53)+vec2(.19,-.26)*p*(.74+1.18*wave.y);
        vec4 im=texture(bolt,q);
        if(abs(x)<k)c=mix(ink,mix(leaf,ice,im.r),im.a);
        else c=mix(rose,blue,ss(.24,.45,l));
        if(abs(abs(x)-k)<.014)c=ice;
        if(f>=6606.&&abs(x)>k)c=src;
    }else if(page==8){
        float r=length(p*vec2(.58,.88));
        float k=p.x+.73*sin(p.y*1.46-.42*n)+.28*p.y-.036*(g.r-.41);
        float blade=k-.67+.31*n;
        if(blade<0.)c=mix(ice,ink,ss(.23,.41,l));
        else if(blade>.41)c=mix(blue,leaf,ss(.26,.46,l));
        if(abs(blade)<.161)c=mix(rose,ice,ss(.46,.66,l));
        if(n>=3.&&n<=4.)c=blade>.21?mix(ice,blue,ss(.33,.54,l)):src;
        if(n>5.)c=blade<.36?mix(ink,leaf,ss(.27,.61,l)):src;
    }else if(page==9){
        float axis=p.y-.28*p.x+.49*cos(.69*p.x+n*.12);
        float d=axis-(.71-.164*n);
        vec2 uv=vec2(.51,.57)+p*vec2(.226,-.31);
        vec4 im=texture(bolt,uv);
        c=mix(blue,ice,ss(.19,.43,l));
        if(d<-.091)c=mix(ice,ink,ss(.34,.54,l));
        if(abs(d)<.16)c=mix(rose,ice,ss(.15,.411,l));
        if(n>=3.&&d>0.)c=mix(leaf,blue,ss(.41,.47,l));
        if(n>=4.&&n<6.)c=d<0.?src:c;
        if(n>=6.)c=d>.072?mix(ice,blue,ss(.19,.45,l)):src;
    }else{
        float cut=abs(p.y-.21*p.x+.3*sin(p.x*.67+.92*n));
        if(cut>.32)c=n<6.?mix(blue,ice,ss(.39,.58,l)):mix(rose,ink,ss(.31,.58,l));
        if(cut<.146)c=mix(leaf,blue,ss(.39,.58,l));
        if(f>=6806.)c=mix(ice,blue,ss(.32,.72,l));
    }
    color=vec4(c,1.);
}
