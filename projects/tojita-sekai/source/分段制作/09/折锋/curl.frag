in vec3 wet,source;
uniform float side;
uniform vec3 loc;
void main(){
    float u=uv.y,y=uv.x;
    float g=scatter(vec2(y*27.7,side))+scatter(vec2(y*116.,4.))*.62;
    float rough=.921-.087*(g-.713)-.038*scatter(uv*213.)-.044*sin(9.*y+side);
    float f0=u-rough;
    float fibre=scatter(vec2((y+.012*u)*738.,u*29.));
    if(f0>.076*ss(.642,.86,fibre)) discard;
    vec3 dye=imprint(wet.xy);
    float k=wet.z;
    float ridge=.49+.14*cos(y*4.1-side)+.11*y;
    float turning=ss(1.4,1.92,k);
    float pattern=lum(dye);
    vec3 shadow=mix(vec3(.025,.112,.28),dye,.10+.82*ss(.28,.76,pattern));
    vec3 c=mix(dye,shadow,ss(.12,1.177,k)*(.754+.07*g));
    c=mix(c,vec3(.04,.115,.408),ss(.31,.0,pattern)*.235);
    float diff=.74+.214*ss(1.57,3.21,k)+.05*y;
    vec3 other=mix(vec3(.304,.51,.816),vec3(.986,.966,.918),ss(1.05,3.27,k)*.81+.18*pattern);
    float crush=.49+.14*cos(y*4.1-side)+.11*y;
    float crease=ss(.025,.0,abs(u-crush));
    vec3 uninked=other*diff+.159*ss(.78,.96,u)*white;
    uninked=mix(uninked,dye,.076+.146*(1.-turning));

    c=mix(c,uninked,turning);
    c=mix(c,vec3(.419,.64,.83),ss(.94,1.9,k)*.24*(.23+.77*fibre));
    c=mix(c,white,.51*crease*ss(.97,.45,turning));
    c=mix(c,china,.95*ss(-.017-.016*fibre,-.005,f0));
    c+=.021*(fibre-.5);
    pixel=vec4(c,1.);
}
