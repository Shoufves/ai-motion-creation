#version 330
//sky05
//paper
uniform vec4 relay;
uniform sampler2D impression;
in vec2 src;
in float pressure;
out vec4 color;
void main(){
    float F=relay.x,i=relay.y;
    vec2 p=src;
    vec2 uv=p*vec2(.28125,.5)+.5;
    vec3 c=texture(impression,uv).rgb;
    float l=dot(c,vec3(.21,.72,.07));
    vec4 ink0=texture(foil,p*.57);
    float s=i==0.?-1.:1.;
    float hem=10.;
    if(F==5825.){
        vec2 q=p-vec2(-.45,-.047);
        float d=length(q)-.588;
        if(i==0.)hem=-d;
        else{
            if(d<=0.||l>.844)discard;
            hem=(i==1.?1.:-1.)*(q.y+.57*q.x-.11*sin(q.x*3.));
        }
    }else if(F==5895.){
        vec2 q=p-vec2(-.19,.12);
        float blade=.921+.69*(p.y-.615);
        float inside=min(.615-p.y,.003+.166*(.615-p.y)-abs(p.x-blade));
        if(i==2.)hem=inside;
        else{
            float slope=p.y+.38*p.x+.207*p.x*p.x-.09;
            hem=s*slope;
            if(inside>-.009||l>.88&&length(q)>.79)discard;
        }
    }else if(F==5966.){
        float cut0=p.x+.13-.19*sin(4.*(p.y+.16))+.17*p.y;
        hem=s*cut0;
        if(abs(cut0)>.54&&l>.853)discard;
    }else if(F==6387.){
        vec2 q=p-vec2(.47,.195);
        float h=length(p-vec2(1.952,-3.293))-3.78;
        if(i==2.)hem=.144-abs(h);
        else{
            hem=s*h-.14;
            if(l>.88&&abs(h)>.337)discard;
        }
        if(i==2.&&dm(q.x*.73,q.y)<.181+.091*pressure)discard;
    }else if(F==6457.){
        vec2 q=p-vec2(.253,-.181);
        vec2 d=rot(-.56-i*PI*.5)*q;
        hem=d.x-abs(d.y);
        if(dm(q.x,q.y)<.26+.21*pressure)discard;
        if(length(q)>.68&&l>.88)discard;
    }else if(F==6527.){
        float rib=p.x+.09+.102*sin(3.21*p.y+.58);
        if(i==2.)hem=.089-abs(rib);
        else{
            hem=s*rib-.086;
            if(l>.917&&abs(rib)>.41)discard;
        }
    }else if(F==6668.){
        float seam=p.y+.387-.372*p.x-.241*p.x*p.x;
        if(i==2.)hem=.115-abs(seam);
        else{
            hem=s*seam-.111;
            if(l>.85)discard;
        }
    }else{
        float seam=p.y-.063-.43*p.x+.23*p.x*p.x;
        hem=s*seam;
        if(l>.81&&abs(seam)>.29)discard;
    }
    if(hem<0.)discard;
    float worn=hem+.008*(ink0.b-.46);
    if(worn<.017&&F!=5825.)c=milk;
    if(worn<.007&&F!=5825.)c=i==1.?copper:Prussian;
    color=vec4(c,1.);
}
