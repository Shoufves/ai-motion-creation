float scatter(vec2 p){
    vec2 i=floor(p),t=fract(p);t=t*t*(3.-2.*t);
    return mix(mix(hash(i),hash(i+vec2(1,0)),t.x),mix(hash(i+vec2(0,1)),hash(i+1.),t.x),t.y);
}
float penline(float d,float w){float a=clamp(.5*fwidth(d),.0001,.047);return ss(w+a,w-a,abs(d));}
vec3 imprint(vec2 p){
    vec2 st=vec2(.442,.573)+rot(-.28)*p*vec2(.134,.212);
    st+=vec2(-.021,.008)*ss(10781.,10952.,f)+vec2(.009,.005)*ss(10797.,10962.,f)*sin(6.*st.yx+vec2(.92,.0));
    return texture(Stratum,ping(st)).rgb;
}
