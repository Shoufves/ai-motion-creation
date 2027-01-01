#version 330
//sky05
in vec2 screen;
uniform vec4 ride,lift;
uniform int paper;
out vec4 color;
void main(){
    vec2 uv=rot(-ride.z)*(screen-lift.xy)/ride.w;
    float lat=ride.y+atan(uv.y,sqrt(1.+uv.x*uv.x));
    vec2 p=vec2(.5+.37*atan(uv.x)-.002*ride.x,.499-.56*lat);
    vec4 a=texture(base,p);
    vec2 st=rot(-.22)*uv*vec2(.302,.44)+vec2(.53,.56-.44*ride.y);
    st.y=1.-st.y;
    vec4 d=texture(cloud,st);
    vec3 c=mix(a.rgb,mix(vec3(.39,.737,1.),vec3(.061,.229,.938),ss(.5,1.5,lat)),ss(.47,.83,lat));
    vec3 far=mix(vec3(.047,.279,.867),ink,ss(.91,1.843,lat));
    vec2 v=uv+vec2(.0,-1.6+ride.y);
    c=mix(c,far,ss(.75,1.78,lat));
    vec4 g=texture(paint,v*vec2(.19,.24));
    vec2 q=rot(.32)*v;
    float seam=q.x+.15*sin(q.y*4.)+.096*(g.b-.5);
    c=mix(c,glacier(.15+.41*g.b+.26*g.g),ss(.65,.09,abs(seam))*ss(.82,1.4,lat));
    float margin=1.-max(abs(2.*st.x-1.),abs(2.*st.y-1.));
    c=mix(c,lith(d.g,blue,azure,pale,ice),ss(.0,.19,margin)*d.a*ss(.24,.89,lat)*.96);
    c+=exp(-17.*length(q))*.28;
    c=core(v,c,.17+.042*lift.z,.18,.37);
    if(paper==1)c=mix(ice,blue,ss(.54,.68,c.g));
    color=vec4(c,1.);
}
