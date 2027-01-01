if(p.x>-.07){
        // A fresh white impression on the cobalt face of the moving relief.
        k=0.;
        float carry=ss(10433.,10442.,f)*ss(10530.,10523.,f);
        vec2 wind=p-vec2(.433,.298);
        float l=lum(c);
        float wing=abs(wind.y+.112*wind.x-.061*wind.x*wind.x);
        float limit=.104+.026*lum(texture(Stratum,vec2(.44,.52)+wind*.68).rgb);
        float cut=ss(limit+.047,limit-.07,wing)*ss(.528,.326,abs(wind.x));
        vec3 dye=mix(vec3(.018,.084,.278),vec3(.045,.226,.602),ss(.08,.79,l));
        c=mix(c,dye,cut*carry*ss(.14,.71,l));
        c=mix(c,night,min(1.,ink)*.73);
    }
