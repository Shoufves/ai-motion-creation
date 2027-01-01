#version 330
//sky05
in vec2 screen;
uniform sampler2D frost,frostB;
uniform vec4 cam,ride;
uniform int page;
out vec4 color;
vec4 branch(vec2 p,bool sw){
    vec2 uv=vec2(.482,.47)+p*vec2(.5,-.5);
    vec4 a=sw?texture(frostB,uv):texture(frost,uv);
    a.a*=ss(.99,.94,max(abs(p.x),abs(p.y)));
    return a;
}
void main(){
    float n=ride.x,t=ride.y;
    vec2 p=rot(cam.z)*(screen-cam.xy);
    vec2 q=p/ride.z+vec2(0.,ride.w);
    float step0=floor(n+.17);
    float draw=ss(-1.,.5,.16*n-q.y-.19);
    vec4 a=texture(paint,q*.48);
    vec4 b=texture(filament,(p+vec2(.012*n,.03*n))*.31);
    float val=b.r*.6+b.b*.38+a.r*.13;
    vec3 sky=lith(val,ink,blue,azure,vec3(.387,.84,1.));
    float high=p.x-.041*p.y-.32*a.r+.24;
    vec3 c=mix(sky,ink,ss(.075,.082,high)*.48);
    float cut0=ss(-.03,.01,p.y-.22*sin(2.61*p.x)-.61+.32*b.g);
    c=mix(c,mix(azure,leaf,.18),cut0*.64);
    vec2 brush=rot(.34)*p*.38+vec2(.5+t*.09,.54);
    vec4 d=texture(cloud,brush);
    float puff=d.a*ss(.51,.34,max(abs(brush.x-.5),abs(brush.y-.5)));
    c=mix(c,glacier(d.g*.68+.21*a.b),puff*.69);
    if(page==1||page==4)c=mix(ice,mix(leaf,pale,b.r),ss(-.18,.01,high)*(.11+.66*val));
    if(page==2)c=mix(rose,orchid(.21+.49*val),.5);
    if(page==3)c=lith(.19+.46*val,ink,vec3(.062,.078,.355),blue,azure);
    vec2 second=rot(1.103+step0*.016)*(q-vec2(-.36,.15))*1.43;
    vec4 k=branch(second,true);
    k.a*=ss(.64,.28,second.x)*ss(-.3,.0,-second.x)*ss(.8,3.,n);
    if(k.a>.52)c=page==1||page==4?mix(blue,azure,k.g):mix(ink,violet,k.b);
    vec2 third=rot(-.24)*(p-vec2(.99-.102*n,-.84+.087*n))*.23;
    k=branch(third,false);
    if(k.a>.3)c=mix(c,page==2?ink:mix(azure,leaf,k.r),.79);
    float pulse=pow(.5+.5*cos(n*PI*2.),2.);
    vec4 back=branch(q+vec2(.017+.007*pulse,-.009),false);
    vec4 h=branch(q,true);
    vec4 v=branch(q,false);
    if(back.a>.52)c=page==2?ice:rose;
    if(h.a>.4&&p.x>.0&&page>=1)c=mix(page>=3?rose:ink,azure,h.r);
    if(v.a>.28){
        float l=v.r*.68+.09*v.g+.17*a.b+.12*b.a;
        vec3 shard=page==1||page==4?glacier(l*.97):beryl(l+.14);
        if(page==2)shard=glacier(l);
        if(v.b>.6&&page!=2)shard=orchid(l+.09);
        if(v.g>.84)shard=mix(shard,ice,.65);
        c=mix(c,shard,ss(.28,.72,v.a));
        c=mix(c,ice,.89*ss(.08,.02,abs(q.y+.71-.15*n)));
    }
    float glint=abs(p.x-.036*p.y+.046);
    c=mix(c,mix(ice,leaf,.2),ss(.014,.002,glint)*ss(-.91,.09,.071*n-q.y));
    color=vec4(c+.032*(a.r-.5),1.);
}
