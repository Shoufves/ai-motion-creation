#version 330
in vec2 src;
in float depth;
in float displacement;
out vec4 pixel;
uniform sampler2D portrait;
uniform float t;
float r(float a,float b){return smoothstep(a,b,t);}
float gate(float a,float b,float x){return smoothstep(a,b,x);}
float sq(float x){return x*x;}
float line(float v,float w){float aa=clamp(.54*fwidth(v),.8,2.1);return 1.-smoothstep(-aa,aa,abs(v)-w);}
float samp(vec2 q){return texture(portrait,q/1254.).x;}
void main(){
    vec2 p=src;
    float age=t-8173.;
    float caught=r(8192.,8206.)*(1.-r(8208.,8225.));
    float soften=r(8199.,8219.);
    float shut=.135*soften+.865*r(8213.,8227.);
    float relax=r(8217.,8235.);
    float mouthgap=3.*caught+19.3*r(8218.,8234.)-3.4*r(8236.,8250.);
    // Blink, lips and fringe are shaded in head coordinates, not screen space.
    float u=abs(p.x-633.),y=p.y;
    p.y+=smoothstep(818.,902.,y)*(-6.*relax+5.*caught);
    p.y+=4.*exp(-sq((p.y-512.)/28.))*soften;
    float bound=mix(466.,580.,smoothstep(45.,652.,p.y));
    float fade=(1.-smoothstep(bound-15.,bound+7.,u))*(1.-smoothstep(1174.,1252.,p.y));
    vec3 hair=texture(portrait,p/1254.,-.49).rgb;
    float lit=hair.x*1.34;
    if (y>562. && y<645. && u>85. && u<362.) {
        float margin=619.-45.*(1.-sq((u-197.)/125.));
        lit*=smoothstep(5.,12.,margin-y);
    }
    float glow=hair.y;
    if(y<6.){
        vec2 d=vec2(633.+(p.x-633.)*(1.+y*.00016)+98.*sin(y*.006),-y*.23+6.);
        lit=mix(samp(d),lit,smoothstep(-11.,5.,y));
        glow=0.;
        fade*=smoothstep(-265.,-24.,y);
    }
    float eye=0.;
    float gleam=0.;
    float iris=0.;
    vec2 m=vec2(633.-u,p.y);
    if(m.x>258.&&m.x<567.&&p.y>545.&&p.y<717.){
        float x=(m.x-323.)/216.;
        float fan=4.*x*(1.-x);
        float upper=622.-33.*fan-2.6*caught+4.*soften;
        float lower=621.+50.*fan+2.2*x;
        float lim=mix(upper,619.+43.*fan+7.*x,shut);
        float a=smoothstep(-.073,.108,x)*(1.-smoothstep(.831,1.033,x));
        float wing=1.-smoothstep(.013,.256,abs(x-.024));
        float rim=m.y-lim;
        float tp=mix(7.4,3.6,shut)*a;
        eye=line(rim,tp)*a;
        float l=mix(619.-60.*x,619.+130.*x,shut);
        l-=290.*sq(x);
        eye=max(eye,line(m.y-l,2.63*wing)*wing*(1.-smoothstep(-.02,.12,x)));
        eye=max(eye,.58*line(rim+14.+6.2*fan,1.)*a*(1.-shut));
        eye=max(eye,line(m.y-lower,.96)*a*(1.-shut));
        for(int i=0;i<5;i++){
            float b=.01+.072*float(i);
            float by=mix(622.-33.*(4.*b*(1.-b))-2.6*caught+4.*soften,619.+43.*4.*b*(1.-b)+7.*b,shut);
            float k=(b-x)*(.95+.21*float(i))*10.4;
            float w=smoothstep(-.23,.19,k)*(1.-smoothstep(.21,1.,k));
            eye=max(eye,w*line(p.y-by-k*mix(-1.7,14.,shut)+4.*k*k,1.8));
        }
        vec2 g=m-vec2(455.+soften*2.,623.-4.*caught+6.*soften);
        float visible=a*(1.-smoothstep(.74,1.,shut))*smoothstep(-.8,1.2,rim)*(1.-smoothstep(-1.,1.,m.y-lower));
        float dist=length(g);
        iris=visible*(1.-smoothstep(48.,52.,dist))*(.62+.15*g.y/50.);
        eye=max(eye,visible*line(dist-50.,1.41)*.84);
        gleam=visible*(1.-smoothstep(6.,9.,length(g-vec2(3.,-2.))));
    }
    float l=clamp(1.-sq((p.x-633.)/(45.+9.*relax)),0.,1.);
    float y0=p.y-853.-3.8*relax+4.*caught;
    float lip=0.;
    if(l>.0&&abs(y0)<42.){
        float top=y0+3.6*l+.31*mouthgap*l+1.31*exp(-sq((p.x-642.)/12.));
        lip=max(line(top,1.62),.84*line(y0+3.6*l-.68*mouthgap*sqrt(l),1.3))*smoothstep(.0,.44,l);
        lip+=.32*line(y0-mouthgap*.75-7.,1.03)*smoothstep(.63,.89,l);
        lip+=.22*relax*exp(-abs(top-.44*mouthgap)*.32)*l;
    }
    pixel=vec4(clamp(max(lit,eye*1.12),0.,1.)*fade,max(lip,.85*gleam),iris+glow*.38,
         fade);
}
