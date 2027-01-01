#version 330
in vec2 vertex;
out vec2 src;
out float depth;
out float displacement;
uniform float t;
float ramp(float a,float b){return smoothstep(a,b,t);}
void main(){
    vec2 v=vertex-vec2(633.,557.);
    float side=sign(v.x);
    float intake=ramp(8185.,8205.)*(1.-ramp(8206.,8227.));
    float lower=ramp(8218.,8235.);
    float release=ramp(8229.,8259.);
    float drop=clamp((t-8227.)/37.,0.,1.2);
    // Cheekbones sit behind the bridge; the cranium continues over her crown.
    float k=abs(v.x);
    float y=v.y;
    float block=1.-smoothstep(692.,1162.,vertex.y)*(.7+.3*side*side);
    float z=409.*sqrt(max(.057,1.-.79*pow(k/527.,2.)-.88*pow(abs(y)/650.,2.)));
    z+=40.*exp(-pow(k/69.,2.)-pow(abs(y-191.)/110.,2.));
    z+=23.*smoothstep(659.,420.,vertex.y);
    if(vertex.y<0.){
        float rad=1.-.71*pow(k/540.,2.);
        float tail=-vertex.y/550.;
        float front=409.*sqrt(max(.057,1.-.79*pow(k/527.,2.)-.88*pow(557./650.,2.)))+23.;
        float ext=.5+sin((tail-.5)*2.)*.5;
        y=-557.-77.*sin(tail*2.3);
        z=mix(front,-344.,min(1.,tail));
    }
    float longHair=smoothstep(276.,470.,k)*smoothstep(296.,1098.,vertex.y);
    float back=smoothstep(966.,1140.,vertex.y)*(1.-smoothstep(145.,276.,k));
    float theta=-.12*intake+.126*lower+.86*release;
    z-=longHair*171.+back*190.;
    float si=sin(theta),co=cos(theta);
    float cy=y*co+z*si;
    float cz=z*co-y*si;
    float rise=drop*drop*(1540.+148.*drop);
    float x=v.x;
    x+=longHair*(10.*sin(.008*y-t*.065)+side*(16.*intake+39.*lower));
    x+=release*(side*longHair*113.-12.);
    cy-=longHair*(23.*sin(.005*y+t*.079)+release*286.);
    cy=mix(cy,y+11.*intake+102.*release,back);
    float lens=1.+release*.31;
    lens*=1.+release*clamp((cz-160.)/2040.,-.23,.18);
    vec2 p=vec2(x,cy)*lens+vec2(0.,-47.+rise-3.*intake);
    depth=cz;
    displacement=release;
    src=vertex;
    gl_Position=vec4(p*vec2(1.125,2.)*.000606,-cz/1638.,1.);
}
