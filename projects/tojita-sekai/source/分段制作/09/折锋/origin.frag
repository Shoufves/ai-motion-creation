uniform vec3 loc,bx,by,bz,last;
uniform vec2 load;
uniform sampler2D Vitreum,Nocturne,Enamel,Watershed;
float grain(float x){
    float a=floor(x);
    return mix(hash(vec2(a,2.7)),hash(vec2(a+1.,2.7)),fract(x))-.5;
}
float fibres(float h){
    return .129*grain(h*7.1)+.094*grain(h*17.2)+.051*grain(h*43.)
        +.033*grain(h*114.)+.017*grain(h*351.)+.007*grain(h*803.);
}
float cut(float d,float w){
    float a=max(.00028,.56*fwidth(d));
    return ss(w+a,w-a,abs(d));
}
uniform sampler2D Rip;
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 ray=normalize(p.x*bx+p.y*by+.91*bz);
    float v=loc.z;
    float dist=last.z-v;
    vec3 zero=voidfield(p,ray);
    if(dist<.91){pixel=vec4(zero,1.);return;}
    vec2 delta=loc.xy-last.xy;
    vec2 travel=ray.xy/ray.z;
    vec2 g=delta+travel*dist;
    vec2 gap=g*(.91/dist);
    float air=ss(75.,120.,v)-ss(138.,171.,v);
    float turn=ss(188.,239.,v)-ss(277.,355.,v);
    float dawn=ss(10721.,10728.,f);
    float approach=ss(10788.,10954.,f);
    float slant=.71-.57*air-1.21*turn+.26*approach;
    vec2 k=rot(slant)*gap;
    vec2 pos=.5+rot(.141)*g*.0031;
    vec3 n=texture(Nebula,ping(vec2(.56,.38)+.753*k+.00032*v)).rgb;
    vec3 midnight=texture(Nocturne,ping(vec2(.4,.55)+k*.61-v*.0004)).rgb;
    vec3 swirl=texture(Stratum,ping(.5+rot(.46)*k*vec2(.672,1.22)+.000571*v)).rgb;
    vec3 sky=texture(Stratum,ping(vec2(.41,.61)+rot(-.32)*g*vec2(.0015,.0036))).rgb;
    vec3 ghost=texture(Watershed,ping(.47+rot(-1.04)*g*vec2(.0024,.0043))).rgb;
    float r=length(k*vec2(.73,1.));
    vec3 bg=vec3(.009,.017,.151)+n*.365+midnight*.19;
    bg+=exp(-7.5*abs(k.x-.34*k.y-.156*k.y*k.y))*vec3(.018,.143,.373)*ss(.12,.47,r);
    bg=mix(bg,mix(china,swirl,.55),(.82*turn+.88*air)*ss(.03,.39,r+.087*lum(swirl)));
    bg=mix(bg,sky,ss(164.,219.,v)*ss(279.,251.,v)*ss(.041,.394,r)*.842);
    float weight=ss(.37,.79,lum(ghost)+.27*lum(sky));
    vec3 day=mix(mix(ghost,blue,.15),sky,.35+.57*weight);
    bg=mix(bg,day,dawn*(.84-.16*approach));
    vec2 q=g/24.;
    float y=q.y/1.135;
    float size0=length(q);
    vec2 seamL=seamAt(y,-1.),seamR=seamAt(y,1.);
    float L=seamL.x-q.x,R=q.x-seamR.x;
    float dir=L>R?-1.:1.;
    float d=max(max(L,R),abs(y)-1.);
    for(int i=0;i<2;i++){
        float side=i==0?-1.:1.;
        vec2 ax=hinge(1.,side)-hinge(0.,side);
        vec2 R=q-hinge(0.,side);
        float along=dot(ax,R)/dot(ax,ax);
        float dist=dot(R,inward(side));
        d=max(d,min(.992-abs(along),.003-dist));
    }
    float grit=tag(dir*y*.92+dir)*.21;
    float fibre=grain(y*666.+dir)*.007+grain(y*2011.)*.004;
    float medium=ss(5.93,1.3,size0);
    vec2 sample0=vec2(.442,.573)+rot(-.28)*q*vec2(.134,.212);
    sample0+=vec2(-.021,.008)*ss(10781.,10952.,f)+vec2(.009,.005)*ss(10797.,10962.,f)*sin(6.*sample0.yx+vec2(.92,.0));
    vec3 sheet=texture(Stratum,ping(sample0)).rgb;
    vec3 c=mix(bg,sheet,medium*(.74+.26*dawn));
    vec3 wet;
    vec3 h=foldPoint(y,dir,.91,wet);
    float height=max(.0,-h.z);
    float shade=ss(.13,-.017,d)*ss(.3,.67,height+.19);
    float reach=(dir<0.?-h.x+seamL.x:h.x-seamR.x)+height*.245;
    float shadow=ss(reach+.043+.07*height,reach-.03,d+grit-.043)*ss(.119,.63,height);
    c=mix(c,vec3(.021,.054,.23),.22*shade+.36*shadow);
    c=mix(c,china,.67*ss(max(.0025,.016+grit),.0,d)*ss(.14,.008,height));
    // Locally project the two overhangs onto the uncut part of the same stock.
    if(size0<2.18 && d>-.02){
        for(int i=0;i<2;i++){
            float side=i==0?-1.:1.;
            vec2 ax=hinge(1.,side)-hinge(0.,side);
            vec2 N=inward(side);
            vec2 R=q-hinge(0.,side);
            float a=dot(ax,R)/dot(ax,ax);
            if(abs(a)>1.)continue;
            vec3 paper;
            vec3 b0=tip(a,side,.931,paper);
            float line=dot(R,N);
            float offset=dot(b0.xy-hinge(a,side),N)+.433*b0.z;
            float width=.015+.081*abs(b0.z);
            float zone=ss(min(.0,offset)-width,min(.0,offset),line)*ss(max(.0,offset)+width,max(.0,offset),line);
            c=mix(c,vec3(.026,.102,.29),.516*zone*ss(.021,.198,-b0.z));
        }
    }
    float b=max(.002,.56*fwidth(q.x));
    pixel=vec4(mix(zero,c,ss(-.017-b,-.012+b,d+fibre)),1.);
}
