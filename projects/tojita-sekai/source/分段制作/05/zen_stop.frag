#version 330
//ink
uniform sampler2D image;
uniform vec4 rim;
in vec2 plane;
out vec4 color;
vec3 samplePrint(vec2 p){
    return texture(image,abs(fract(.25-p/vec2(7.111111,4.))*2.-1.)).rgb;
}
void main(){
    vec2 p=spin(-aim.z)*(plane-aim.xy);
    float idx=floor(clock.w+.18);
    float shear=p.x+.27*p.y;
    float sep=.394+.041*rim.x;
    float k=floor(shear/sep+.5);
    float u=abs(fract(shear/sep+.5)-.5)*2.;
    float v=abs(p.y+.16*sin(p.x*2.+clock.w));
    vec4 brush=texture(foil,plane*.491);
    vec3 col=samplePrint(plane);
    float stage=step(abs(k)*1.23,clock.w);
    float n=mod(k+stage,4.);
    if(abs(k)>.1&&abs(k)<5.){
        vec2 q=vec2(shear,p.y+sign(k)*(.08+.29*wave(k*.21+clock.w)));
        q=spin(aim.z)*vec2(q.x-.27*q.y,q.y)+aim.xy;
        col=samplePrint(q);
        float c=.16*col.r+.61*col.g+.23*col.b+.06*brush.r;
        float edge=.64+.19*wave(.76*k+clock.w*.49);
        float t=step(.56,.51*brush.b+.34*brush.g+.32*v);
        if(n==0.)col=c>.47?midnight:mix(silk,ice,c);
        if(n==1.)col=c>.44?ice:mix(ink,cobalt,smoothstep(.1,.35,c));
        if(n==2.)col=c>.51?ink:mix(poppy,cherry,c);
        if(n==3.)col=c>.44?mint:mix(ink,cobalt,c);
        if(u>edge)col=mix(col,midnight,.51+.35*t);
        if(abs(u-edge)<.021||u>.971)col=ice;
        if(abs(k)<clock.w*.49)col=samplePrint(q);
        if (abs(k)==floor(clock.w*.49)&&u<.033)col=mint;
    }
    float l=dash(vec2(shear,p.y)*vec2(.65,.83));
    if(l<.61+.063*idx)col=ice;
    if(l<.5+.063*idx)col=mix(cobalt,midnight,.58+.27*brush.b);
    if(l<.39+.06*idx)col=mix(mint,ice,rim.x);
    if(l<.27+.07*idx)col=samplePrint(plane*.83);
    color=vec4(col,1.);
}
