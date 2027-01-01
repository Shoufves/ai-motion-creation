#version 330
uniform sampler2D ink, second;
uniform vec3 dark, mid, pale, glint;
uniform vec4 prop,fx;
uniform vec2 fracture;
uniform vec2 scribe;
uniform vec4 portal;
uniform float aspect,frame;
uniform vec2 dims;
uniform int kind, mode;
in vec2 uv;
in vec3 p,point;
out vec4 color;
const float pi=3.14159265;
float hash(vec2 p) {
    vec3 p3=fract(vec3(p.xyx)*.1031);
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
vec3 tri(float t) {
    return mix(mix(dark,mid,smoothstep(.02,.51,t)),mix(pale,glint,smoothstep(.76,.99,t)),smoothstep(.47,.78,t));
}
float printgrain(vec2 st) {
    float z=dot(st,vec2(.87,-.5));
    float w=dot(st,vec2(.5,.87));
    return .48*sin(z)*sin(w)+hash(floor(st))-.5;
}
float pin(vec2 q,float seed) {
    vec2 cell=floor(q);
    float h=hash(cell+seed);
    vec2 d=fract(q)-.13-.74*vec2(hash(cell+43.1),hash(cell-9.4));
    float r=.037*pow(h,8.)+.005;
    float a=1.-smoothstep(r*.34,r+.013,length(d));
    return a*(.3+.7*h);
}
float slope(vec2 d,float force) {
    return .411*d.y+force*(.082*sin(4.*d.y)-.115*d.y*d.y);
}
float shore(vec2 d,float side,float gap,float force) {
    return side*(d.x+slope(d,force))-gap*(1.-.19*d.y*side);
}
void main() {
    vec2 sc=gl_FragCoord.xy/dims;
    vec2 q=(sc-.5)*vec2(2.*aspect,2.);
    vec4 I=texture(ink,uv);
    vec2 tt=(sc-.5)*.74+vec2(.5+fx.z,.5+fx.w);
    tt.y=1.-tt.y;
    vec4 J=texture(second,tt);
    float l=I.r;
    float alpha=I.a;
    float grit=printgrain(sc*vec2(1950.,1110.));
    vec2 a=uv*2.-1.;
    float r=length(a);
    float theta=atan(a.y,a.x);
    if(mode==21){
        vec2 pos=uv;
        bool torn=portal.x==2.;
        bool pass=portal.x==1.;
        float lip=1.;
        if(torn){
            vec2 rel=q-vec2(.196,-.008);
            lip=shore(rel,portal.z,fracture.x,portal.y);
            if(lip<0.)discard;
            // Pull each half back to its position on the unbroken sheet before sampling.
            float bow=1.+.28*portal.y*min(1.,fracture.x);
            float y=rel.y-.118*fracture.x*portal.z;
            vec2 uncut=vec2(portal.z*lip*bow-.411*y,y);
            pos=.5+uncut*vec2(1.,-1.)*(2048./2368.)/portal.w;
            if(any(greaterThan(abs(pos-.5),vec2(.499))))discard;
        }
        pos.x+=fx.x*(.46*sin(6.1*uv.y+fx.z)+.13*cos(13.*uv.y))/prop.z;
        pos.y+=fx.x*.31*sin(5.7*uv.x+fx.z*.57)/prop.z;
        float px=prop.z/2048.;
        float aa=.67*1080./dims.y;
        float d=texture(ink,pos).r*px;
        float fine=clamp(prop.z/338.,.62,1.24);
        vec2 reg=vec2(2.2,2.4)*fine+vec2(.28,-.17)*fx.x;
        float foil=texture(ink,pos-reg/(px*2368.)).r*px;
        float frontier=.38*pos.x+.45*pos.y+.17*J.g+.018*grit;
        float arrival=smoothstep(-.6,.36,prop.x*1.61-frontier-.11);
        float opacity=prop.y*smoothstep(.0,.97,prop.x)*(.73+.27*arrival);
        float rim=.25+.36*step(2.5,fx.z);
        if(portal.x==4.){
            float border=1.-smoothstep(.72*scribe.y,.72+aa,abs(d));
            if(border<.01)discard;
            vec3 echo=portal.z>1.5?pale:vec3(1.,.23,.41);
            if(frame>=7634.&&frame<7651.)echo=mid;
            color=vec4(echo,border*prop.y*(1.-.16*portal.z));return;
        }
        if(portal.x==3.){
            float line=smoothstep(-aa-.16,aa-.16,d);
            if(line<.001)discard;
            float fly=clamp((frame-7581.)/123.,0.,1.);
            float turn=smoothstep(7661.,7694.,frame);
            float z=.16+.67*sc.x+.125*sin(4.*fly*3.14)-.092;
            float axis=.19*q.x-.17*q.x*q.x+q.y+.13*sin(q.x*1.7+fly*6.);
            float h=.50-.55*mix(axis,q.y,turn)-.12*cos(29.*fly);
            vec4 glass=texture(second,vec2(z,clamp(h,.002,.998)));
            float city=.12+.74*glass.r+.16*glass.g+.05*grit;
            float edge=smoothstep(0.,.18,d/26.);
            vec3 chrome=mix(vec3(.23,.78,.87),glint,city);
            vec3 wood=mix(vec3(.03,.10,.32),vec3(.14,.45,.79),city);
            vec3 material=mix(chrome,wood,smoothstep(.09,.54,city)*.83);
            if(frame>=7634.&&frame<7651.)material=mix(dark,mid,city);
            if(frame>=7651.)material=mix(glint,mix(pale,mid,city),.82);
            vec3 col=mix(glint,material,portal.y*edge);
            if(d>4.&&d<5.4)col=mix(col,mid,portal.y);
            if(frame>=7651.&&d<3.)col=vec3(1.,.18,.35);
            if(frame>=7692.){
                float dry=smoothstep(7692.,7704.,frame);
                float cutoff=-1.1+2.23*dry+.035*sin(5.*q.x+J.g);
                if(q.y<cutoff)discard;
                if(q.y<cutoff+.02)col=glint;
            }
            color=vec4(col,line*opacity);return;
        }
        float line=smoothstep(-rim-aa,-rim+aa,d);
        float base=smoothstep(-aa-.36,aa-.36,d);
        float shift=smoothstep(-aa,aa,foil)*(.77+.14*sin(fx.y*2.))*smoothstep(.03,.56,prop.x);
        float stroke=max(line,shift);
        float deep=0.;
        if(pass || torn) {
            vec2 center=pass?vec2(.68454,.72929):vec2(.5);
            vec2 slope=(pos-center)*(.026+.087*portal.y);
            float dist=-100.;
            for(int i=1;i<=7;i++)dist=max(dist,texture(ink,pos+slope*(float(i)/7.)).r*px);
            deep=smoothstep(-aa,aa,dist);
            stroke=max(stroke,deep);
        }
        float spread=exp(-max(0.,-d-rim)*.18)*(.042+.17*step(2.5,fx.z));
        if(max(stroke,spread)*opacity<.001)discard;
        float gleam=exp(-34.*pow(abs(frontier-1.26*prop.x+.19),2.));
        vec3 fill=mix(pale,glint,.88+.06*J.g+.038*grit+.05*sin(2.4*fx.y+4.6*pos.y));
        fill=mix(fill,glint,.66*gleam);
        // Negative plate on white paper. The same slit as the folded sky changes the type.
        float v=q.y+.008;
        float side=q.x-.196+slope(vec2(0.,v),fracture.y);
        float inkOpen=fracture.x;
        float cut=prop.w*(1.-smoothstep(-.021,.021,inkOpen*(1.-.19*v*sign(side))-abs(side)));
        fill=mix(fill,mix(dark,mid,.08+.16*J.g),cut);
        vec3 key=mix(dark,glint,cut);
        vec3 paper=mix(key,vec3(1.,.146,.363),shift*.43);
        if(pass||torn) {
            float skin=.52*J.g+.33*J.r+.08*grit+.12*sin(.017*d+J.g*3.);
            vec3 tint=mix(vec3(.05,.24,.61),vec3(.48,.98,.94),skin);
            float redSide=torn?step(0.,portal.z):smoothstep(.5,.72,pos.x+.08*sin(pos.y*6.));
            tint=mix(tint,mix(vec3(.5,.012,.24),vec3(1.,.415,.58),skin),redSide);
            paper=mix(paper,tint,deep);
            if(pass){
                float t=smoothstep(.55,3.,portal.w);
                fill=mix(fill,mix(vec3(.16,.44,.81),glint,.47+.48*skin),t);
                if(d>5. && d<9.)fill=mix(fill,mid,t);
            }
            if(torn){
                fill=mix(fill,mid,.28*portal.y*J.g);
                if(lip<.022)fill=vec3(1.,.13,.32);
                if(lip<.006)fill=glint;
            }
        }
        paper=mix(paper,key,line);
        vec3 col=mix(paper,fill,base);
        if(portal.x==0.&&!torn&&fx.z<1.5){
            col=fill;
            if(fx.z<.5){
                // Cut the letter on two fine printing seams, never outline the whole contour.
                float rail=min(abs(pos.y-.363),abs(pos.y-.711));
                if(rail<.0016)col=mix(mid,vec3(1.,.24,.42),step(.46,pos.x));
            }
            color=vec4(col,opacity*base);return;
        }
        if(portal.x==5.){
            col=mix(col,mix(glint,vec3(.62,.96,1.),pos.y),portal.y*base);
        }
        color=vec4(col,opacity*max(spread,stroke));return;
    }
    if(mode==23){
        if(I.a<.45)discard;
        color=vec4(texture(second,sc).rgb,1.);
        return;
    }
    if(mode==24){
        // The city is intaglio on one face, cloud on the other.
        if(r>1.)discard;
        float z=sqrt(1.-r*r);
        vec2 pos=.5+a*(.32+.135*(1.-z));
        pos.x+=.15*prop.x;
        float k=texture(ink,pos).r;
        float n=texture(second,vec2(pos.x,1.-pos.y)).g;
        float c=a.y+prop.y+.21*(1.-z)+.039*n;
        float tone=c<0.?.83-.7*n:.1+.8*k;
        if(abs(c)<.023||r>.96)tone=.04;
        if(abs(c)<.008||r>.98)tone=.98;
        if(abs(c-.051)<.006||abs(r-.933)<.006)tone=.94;
        color=vec4(tri(tone+.048*grit),1.);return;
    }
    if(mode==25){
        if(r>1.)discard;
        float d=r+prop.x*r*(1.-r);
        vec2 st=.5+.5*d*a/max(r,.0001);
        float k=texture(ink,st).r;
        l=.08+.84*k+.07*grit;
        if(r>.96||d<.36)l=.03;
        if(abs(d-.398)<.009)l=.9;
        color=vec4(tri(l),1.);return;
    }
    if(mode==27){
        float side=prop.z;
        vec2 rel=q-vec2(fx.y,0.);
        float cs=cos(prop.x),sn=sin(prop.x);
        vec2 bp=mat2(cs,-sn,sn,cs)*rel;
        float edge=side*bp.y-prop.y-(.083+.048*fx.x)*bp.x*bp.x*fx.z;
        float span=.205+.13*fx.x+.068*sin(bp.x*1.24+fx.x);
        if(edge<0.||edge>span+.32)discard;
        float u=fract(.34*bp.x+prop.w*.347);
        float w=edge/span;
        vec4 plate=texture(ink,vec2(u,clamp(1.-w*.72,0.,1.)));
        vec4 cloud=texture(second,vec2(u,.24+.43*w));
        float h=.17+.54*plate.r+.21*cloud.r+.044*grit;
        if(w>1.&&plate.a<.52)discard;
        if(w<.044||abs(w-.134)<.013)h=.98;
        if(w<.014||abs(w-.205)<.014)h=.08;
        color=vec4(tri(h),1.);return;
    }
    if(mode==28){
        float dist=abs(q.y+.008)-.051*q.x*q.x*(1.-prop.x);
        float reach=1.35*prop.x;
        if(dist>reach)discard;
        float h=reach-dist;
        float l=.15+.34*I.r+.54*min(1.,1.63*h);
        if(h<.012)l=.026;
        color=vec4(tri(l),1.);return;
    }
    if(mode==29){
        float rim=prop.x+.08*q.x*q.x*prop.z+.027*sin(2.*q.x+prop.w);
        float h=rim-q.y;
        if(h<0.)discard;
        float bend=.112*pow(h+.01,.62)*sin(h*138.+q.x*9.+frame*.38)*(.15+J.g);
        vec2 st=vec2(.1+.7*sc.x+.24*prop.y+bend,.38+.62*h+.052*J.g);
        float tone=texture(ink,clamp(st,vec2(.01),vec2(.99))).r;
        float d=.71*tone+.31*J.g+.04*grit;
        if(h<.022)d=.15;
        if(h<.012||abs(h-.032)<.003)d=.98;
        vec3 hue=mix(tri(d),glint,.41-.26*h);
        if(h>.061 && bend>.028)hue=mix(hue,pale,.43);
        color=vec4(hue,1.);return;
    }
    if(mode==30){
        float edge=q.x-prop.x-prop.y*q.y-prop.z*q.y*q.y;
        if(edge<0.)discard;
        float h=.06+.52*I.r+.18*J.g+.057*grit;
        vec3 hue=tri(h);
        if(edge<.042)hue=vec3(.064,.22,.47);
        if(edge<.009||abs(edge-.068)<.0017)hue=vec3(.41,.84,.98);
        if(edge<.003)hue=vec3(1.,.22,.38);
        color=vec4(hue,1.);return;
    }
    if(mode==31){
        float shift=q.x-prop.x-prop.y*q.y-prop.z*q.y*q.y;
        float matte=smoothstep(-.15,.197,shift);
        vec3 sky=tri(.077+.37*I.r+.063*grit);
        color=vec4(mix(texture(second,sc).rgb,sky,matte),1.);return;
    }
    if(mode==20){
        // The slit and the left/right cut of the character share one normal.
        vec2 d=q-vec2(.196,-.008);
        float h=d.x+.411*d.y;
        float v=d.y-.411*d.x;
        float w=.002+prop.w*.007;
        float d0=abs(h);
        float d1=abs(h-.13*(v+.38)-.018*sin(11.*v)-.024);
        float d2=abs(h+.27*(v-.43)+.019*sin(8.*v));
        if(d0<w && abs(v)<prop.x){
            color=vec4(d0<.45*w?glint:dark,1.);return;
        }
        if((d1<w && v<-.3 && v>-.3-prop.y) || (d2<w && v>.3 && v<.3+prop.z)){
            color=vec4(mid,1.);return;
        }
        discard;
    }
    if(mode==17){
        // The last typeset plate is cut on a diagonal. A separate impression appears on its back.
        float side=prop.x, open=prop.y;
        vec2 rel=q-vec2(.196,-.008);
        float gap=shore(rel,side,open,prop.z);
        if(gap<.0)discard;
        float curl=clamp(.22*open+.021*prop.z,.004,.45);
        vec2 src=q-side*vec2(open*.965,open*.084);
        src.x+=side*.23*open*rel.y*rel.y;
        vec2 tt=.5+src/vec2(3.55555,2.);
        vec3 face=texture(second,clamp(tt,vec2(.004),vec2(.996))).rgb;
        if(gap<curl){
            float u=gap/curl;
            float v=.065+.88*uv.y;
            vec4 underside=texture(ink,vec2(.2+.63*sqrt(u),v));
            face=tri(.08+.72*underside.r+.28*sin(u*6.28));
            if(u<.05 || u>.94)face=glint;
            if(u>.72 && u<.75)face=mid;
        }
        if(gap<.007)face=vec3(1.,.16,.41);
        color=vec4(face,1.);return;
    }
    if(mode==18){
        // A cross-section through several strata of the same sky.
        vec2 h=q-prop.xy;
        h=mat2(cos(prop.z),sin(prop.z),-sin(prop.z),cos(prop.z))*h;
        float edge=h.x-.19*h.y*h.y-.06*h.y+.007*(J.r-.5);
        if(edge<0. || edge>prop.w)discard;
        float t=edge/prop.w;
        vec2 st=vec2(.07+.84*t,.5-.31*h.y);
        vec4 paper=texture(ink,clamp(st,vec2(.001),vec2(.999)));
        float val=.05+paper.r*.84+.09*J.r;
        if(t<.06)val=.085;
        if(t<.024 || abs(t-.105)<.009 || t>.97)val=.97;
        if(edge<.003)val=.01;
        color=vec4(tri(val),1.);return;
    }
    if(mode==19){
        // The underside of the glove remains dark and the seam catches the star.
        if(I.a<.45)discard;
        vec2 d=q-prop.xy;
        float shine=exp(-1.45*dot(d,d));
        vec3 seam=mix(pale,glint,.3+.67*shine);
        vec3 fabric=mix(dark,mid,.18*J.g+.7*I.g+.3*shine);
        vec3 col=mix(fabric,seam,smoothstep(.67,.93,I.g));
        color=vec4(col+.015*grit,1.);return;
    }
    if(mode==1){
        // A spun plate with two distinct strata of moving star dust.
        vec2 v=q-prop.xy;
        vec2 m=mat2(cos(prop.z),sin(prop.z),-sin(prop.z),cos(prop.z))*v;
        vec2 b=m*prop.w;
        float t=length(b);
        float dist=abs(b.y-.26*b.x+.15*sin(b.x*2.));
        float cloud=.49*J.g+.51*I.r;
        float d=clamp(.74-.7*dist,0.,.82)*(.12+.81*cloud);
        l=clamp(.1+.48*I.r+.28*cloud-.12*t+d+.042*grit,.03,.95);
        vec3 col=tri((l-.5)*fx.y+.5+fx.x);
        float s=max(pin(13.*b,31.),pin(25.1*b+.01*frame,11.)*.67);
        color=vec4(mix(col,glint,s),1.);return;
    }
    if(mode==2 || mode==12){
        // Actual type in R, separate metal inset in G, keyline in B.
        if(I.b<.38)discard;
        if(mode==12 && I.g>.5)discard;
        float rise=uv.x+.23*uv.y+.036*J.g;
        if(rise>prop.x)discard;
        vec3 col=mix(dark,mid,smoothstep(.1,.86,I.r));
        vec3 shade=mix(pale,glint,.63*J.r+.23*uv.y+.14*grit);
        if(prop.y>.5)shade=mix(glint,pale,clamp(.34*J.g+.8*uv.y-.25,0.,1.));
        if(prop.z>.0)shade=mix(shade,tri(.9*J.r+.1*J.g),prop.z);
        float glare=exp(-125.*pow(abs(rise-prop.w),2.));
        col=mix(col,mix(shade,glint,glare),smoothstep(.03,.83,I.g));
        if(rise>prop.x-.067)col=glint;
        color=vec4(col,1.);return;
    }
    if(mode==3 || mode==13){
        if(r>1.)discard;
        float z=sqrt(max(0.,1.-r*r));
        float phase=a.x*cos(prop.x)-a.y*sin(prop.x);
        float v=phase+prop.y*z;
        if(mode==13 && v<0.)discard;
        float shine=abs(r-.91);
        l=.52*I.r+.29*J.g+.24*(1.-z)+.047*grit;
        l+=.11*sin(153.*v+3.*J.g)*smoothstep(.0,.3,z);
        if(v<0.)l*=.23;
        if(r>.955||abs(v)<.012)l=.98;
        if(r>.985)l=.07;
        if(shine<.008)l=.17;
        if(mode==13 && r<.055)discard;
    }
    if(mode==4 || mode==14){
        // Reverse face of the blue vault. Unroll one continuous print across the leaves.
        vec2 st=prop.xy+uv*prop.zw;
        vec4 sky=texture(ink,st);
        vec4 soul=texture(second,st);
        float edge=min(uv.x,1.-uv.x);
        float seam=min(uv.y,1.-uv.y);
        float n=dot(normalize(cross(dFdx(p),dFdy(p))),vec3(.26,.41,.87));
        l=.85*sky.r+.15*soul.g+.24*(n-.63);
        float paper=sky.g*.3+sky.r*.7+.065*grit;
        if(!gl_FrontFacing)l=.15+.82*soul.r;
        if(mode==14){
            float w=pow(abs(uv.x-.5)*2.,2.1);
            if(uv.y<w*.17||uv.y>1.-.09*w)discard;
            seam=min(uv.y-.17*w,1.-.09*w-uv.y);
        }
        if(edge<.095)l=.06+.25*paper;
        if(abs(edge-.091)<.007||abs(edge-.135)<.003||edge<.024)l=.95;
        if(seam<.029)l=.95;
        if(seam<.014||edge<.009)l=.03;
        if(edge<.007&&seam>.02){color=vec4(1.,.275,.485,1.);return;}
        alpha=1.;
    }
    if(mode==5){
        // The seam narrows to a blade at either end, like the porcelain in 03.
        float u=uv.x;
        float width=pow(max(.0,sin(pi*u)),prop.x)*(.71+.29*u);
        float e=abs(a.y-.06*sin(6.*u)*width)/max(.001,width);
        if(e>1.)discard;
        l=.14+.64*I.r+.14*J.r;
        if(e>.71)l=.06+.2*J.r;
        if(e>.87||abs(e-.67)<.021)l=.96;
        if(e>.971)l=.07;
    }
    if(mode==6){
        float side=uv.x-prop.x-prop.y*(uv.y-.5)+.014*(I.g-.5);
        if(side*prop.z<0.)discard;
        if(abs(side)<.006)l=.99;
        if(abs(side)<.002)l=.08;
    }
    if(mode==7){
        if(r>1.||r<prop.x)discard;
        float rel=(r-prop.x)/(1.-prop.x);
        float k=.35+.32*cos(4.*theta+prop.y)+.11*sin(37.*theta);
        l=k*.75+.44*I.r+.12*grit;
        if(rel<.09||rel>.92)l=1.;
        if(abs(rel-.18)<.024||abs(rel-.85)<.018)l=.02;
        if(prop.z>.0 && cos(theta-prop.y)<prop.z-1.)discard;
    }
    if(mode==8){
        float t=a.y-prop.x*a.x*a.x-prop.y*a.x;
        float h=prop.z*t+.015*(J.g-.5);
        if(h<prop.w)discard;
        if(h<prop.w+.023)l=.91;
        if(h<prop.w+.008)l=.08;
    }
    if(mode==9){
        // Curved nacre spline, R is the brightness of the printed ribs.
        float e=abs(a.y);
        float h=I.g;
        l=.7*I.r+.19*h+.13*J.r;
        if(e>.93)l=.065;
        if(e>.98||abs(e-.91)<.014)l=.98;
    }
    if(mode==10&&r>1.)discard;
    if(mode==11){
        float gate=a.x*cos(prop.x)+a.y*sin(prop.x);
        if(gate>prop.y)discard;
        if(gate>prop.y-.05)l=1.;
        if(gate>prop.y-.02)l=.04;
    }
    if(mode==15){
        if(I.a<.36)discard;
        vec3 useInk=mix(tri(.45*J.r+.54*I.r),pale,.36*I.r);
        float border=length(vec2(dFdx(I.a),dFdy(I.a)));
        color=vec4(mix(useInk,glint,clamp(border*1.2,0.,1.)),1.);return;
    }
    if(mode==16){
        if(I.a<.39)discard;
        vec3 old=texture(second,sc).rgb;
        color=vec4(mix(old,tri(I.r),prop.x),1.);return;
    }
    if(alpha<.41)discard;
    if(kind==1){
        vec3 n=normalize(cross(dFdx(p),dFdy(p)));
        l+=.21*(dot(n,normalize(vec3(-.55,.53,.78)))-.61);
        if(I.b>.64)l+=.29;
    }
    color=vec4(tri((l-.5)*fx.y+.5+fx.x),1.);
}
