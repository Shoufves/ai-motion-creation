#version 330
//common
uniform sampler2D film,cliffs;
uniform vec4 nearby;
void main(){
    vec3 col=texture(film,pos*vec2(.28125,.5)+.5).rgb;
    bool beginning=f<5050.;
    float shift=beginning?nearby.x:nearby.y;
    float sweep=beginning?.54+3.87*pow(shift,1.66):-3.77+7.88*shift;
    float a=beginning?.524:-.88;
    vec2 p=swivel(pos,a);
    float axis=p.x-sweep-.156*p.y*p.y;
    float scale=beginning?1.:.61;
    for(int i=0;i<3;i++){
        float v=float(i);
        float r=(axis-.68*(v-1.)*scale)/scale+.18*shift*v;
        float k=.285-.061*v;
        float tooth=fleck(vec2(.88*r,p.y*.18-nearby.w*.61));
        vec3 hi=(i==1&&!beginning)?rose:aqua;
        float chisel=texture(cliffs,mirror(vec2(.78*r,.52*p.y-.46*nearby.w))).r;
        vec3 ink=engraved(.036+.11*chisel+.12*tooth,indigo,blue,hi);
        ink=mix(ink,hi,band(r+.68*k,.038+.024*tooth));
        ink=mix(ink,chalk,band(r+.74*k,.008));
        ink=mix(ink,chalk,band(r-.82*k,.007));
        col=mix(col,ink,band(r,k));
        col=mix(col,ice,band(r+k,.009));
        col=mix(col,chalk,band(r-k-.045,.004));
    }
    page(col);
}
