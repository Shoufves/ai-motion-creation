if(f>10238.){
        float spill=ss(10238.,10250.,f);
        vec2 q=p+vec2(-sign(p.x)*.015,.195)*(1.-spill);
        float silhouette;
        vec3 bank=printMemory(0,q,q,silhouette);
        vec2 orb=vec2(.43-.26*p.x,.596+.73*p.y);
        float tide=lum(texture(Stratum,ping(orb)).rgb);
        float fold=p.y+.7*p.x-.171*p.x*p.x;
        float rightLip=abs(p.x)+.073*tide+mix(-1.11,.444,spill);
        float valley=ss(.076,.008,abs(fold+.18)+.036*tide);
        float bridge=ss(.325,.26,abs(fold-.09)-.088*tide);
        float open=ss(.092,.102,rightLip-.42);
        float window=ss(.127,.172,rightLip-.378+.11*bridge)*ss(.984,.22,abs(fold+.08));
        float key=ss(.04,.093,abs(p.x)-.554+.084*tide-(1.-spill)*.64);
        float crest=max(silhouette*max(key,open),max(valley,bridge)*window);
        c=mix(c,bank,crest);
    }
