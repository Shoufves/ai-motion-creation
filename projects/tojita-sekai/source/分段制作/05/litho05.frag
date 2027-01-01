#version 330
//sky05
uniform vec4 ride,wave,cam;
uniform sampler2D negative,fern;
uniform int style;
in vec2 screen;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    float m=ride.w,n=floor(m+.21);
    float a=wave.z,d=wave.w;
    vec2 q=p;
    vec4 v=texture(paint,q*.26+.021*n);
    vec4 g=texture(filament,q*.48+v.rg*.041);
    float curl=.24*q.x*q.x-.24;
    float fold=style==0?q.y-.42*q.x+.11*q.x*q.x:q.x-.42*q.y*q.y+.23*q.y;
    float pos=fold+.024*(g.g-.66);
    float edge=abs(pos);
    vec3 orig=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    float l=orig.g*.61+orig.r*.28+orig.b*.15;
    vec3 sky=style==0?ice:ink;
    vec3 low=style==0?blue:rose;
    vec3 mid=style==0?rose:leaf;
    float tip=style==0?q.x:q.y;
    float tangent=tip+.32*sin(1.2*tip);
    float envelope=.42+.094*n+.36*wave.w;
    float bevel=.134+.031*cos(n*1.23)+.32*wave.w;
    vec3 c=mix(low,sky,ss(.36,.44,l));
    if(edge>envelope)c=mix(sky,mix(mid,low,ss(.37,.55,l)),ss(.63,.71,l));
    if(pos<.0)c=mix(ink,mix(blue,ice,ss(.48,.58,l)),ss(.23,.28,l));
    if(edge<bevel)c=mix(mid,sky,ss(.57,.69,l));
    if(edge<.018)c=style==0?ink:ice;
    float segment=floor(tangent*.73+.69+.22*pos);
    float width=.031+.25*ss(.06,.78,abs(tangent));
    vec2 uv=q;
    uv.y+=.25*segment;
    float opening=abs(tip-.3*(n-3.));
    if(n<.5&&edge>.23)c=mix(orig,c,.64);
    if(n>1.&&edge<.092+.31*opening)c=style==0?glacier(l):orchid(l);
    if(abs(opening-.53)<width*.132*ss(.87,.23,edge))c=mid;
    if(style==1&&n>=3.)c=mix(c,ice,ss(.53,.18,edge)*ss(.69,.82,l));
    if(d>.01)c=mix(c,orig,ss(-.06,.01,d-edge));
    color=vec4(c+.048*(g.a-.51),1.);
}
