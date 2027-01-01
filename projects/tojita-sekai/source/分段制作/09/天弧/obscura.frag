uniform vec3 grip;
void main(){
    vec2 p=(uv-.5)*sz;
    int i=station;
    vec2 point=aim(i);
    float j=f-10250.;
    vec3 wob=mix(grip,lunarHold(j),ss(10382.,10389.,f));
    float step1=ss(.44,1.028,t);
    float swing=ss(.425,.926,t);
    float dz=float[8](.302,.284,.224,.314,.284,.47,.618,.543)[i];
    float scale=pow(dz,step1);
    float tilt=swing*(1.-swing)*float[8](-.243,.29,-.34,-.35,.21,.27,-.22,-.29)[i];
    vec2 dir=rot(wob.z)*p+wob.xy;
    vec2 move=rot(tilt)*dir;
    vec2 front=point*swing+move*scale/(1.+.23*sin(PI*step1)*dot(point,p));
    vec2 far=point*.48*swing+move*mix(1.,scale,.48)+wob.xy*.68;
    float alpha;
    vec3 current=printMemory(i,front,far,alpha);
    if(i==7){
        float z=ss(.39,1.,t);
        vec2 u=vec2(front.x,seam(front.x)+(dir.y-seam(dir.x))*(1.-.33*z));
        current=printMemory(i,u,far,alpha);
    }else{
        vec2 q=(front-point)/dz;
        float body;
        vec2 bg=q+(.76-.76*step1)*point*.22+.64*wob.xy;
        vec3 next=printMemory(i+1,q,bg,body);
        float mask=bridge(q,i,body,ss(.515,.914,t));
        if(i==0 && t<.86){
            // The upper arcades belong behind the right planted cliff.
            float shot=ss(.43,.815,t);
            vec2 ledge=vec2(max(.58,.724+.412*(q.x+.19)),.464+.51*(q.y-.022));
            vec4 footing=plate(Banks,ledge);
            footing=toned(footing,vec3(.678,.766,.91),.42);
            current=over(current,footing*ss(.94,.45,q.y)*ss(.71,.41,q.x)*ss(.72,.57,t));
            float summit=ss(.081,-.089,q.y)*ss(.834,.26,q.x);
            next=mix(next,mix(china,lapis,ss(.25,.91,lum(next))),.957*(1.-shot)*summit);
            mask*=1.-(1.-shot)*alpha*(1.-.84*summit);
        }
        if(i==3){
            float foam=ss(-.45,-.15,q.y)*ss(1.1,.72,abs(q.x));
            vec3 plume=mist(current,vec2(q.x*.53,q.y-.34+.07*sin(q.x*7.)),1,white);
            current=mix(current,plume,foam*(1.-ss(.45,.72,t)));
        }
        if(i==3)mask*=1.-alpha*ss(.864,.493,t);
        current=mix(current,next,mask);
        if(i==3&&t<.8){
            vec2 flare=vec2((q.x-.582)*.49-.036*since(3),(q.y-.35)*.78);
            vec3 veil=mist(current,flare,0,white);
            current=mix(current,veil,ss(.8,.48,t));
            vec4 splash=scarp(front);
            current=over(current,splash*ss(1.11,.914,q.x)*ss(.631,.448,q.y)*ss(.788,.496,t));
        }
    }
    float grain=hash(floor(vec2(1280.,720.)*uv)+floor(f)*.73)-.5;
    vec3 glaze=mix(current,vec3(.982,.898,.819),.027)+.028*grain;
    pixel=vec4(glaze,1.);
}
