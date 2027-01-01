// Six separate strikes propagating on the ONE receding wake, in world metres.
if(f>9125.&&f<9154.){
    const float impact[6]=float[6](9126.,9127.61,9129.14,9130.56,9132.36,9134.12);
    for(int i=0;i<6;i++){
        float age=f-impact[i];
        if(age<-.27||age>17.)continue;
        float k=float(i);
        float across=18402.-77.*k+19.*sin(1.55*k);
        float dt=(u-across-.77*min(12.,age)*17.)/132.;
        vec2 grain=vec2(.5+dt*.44-.27*v,.54+(v-.24)*1.4+.26*dt);
        if(mode==217.)grain.y=1.-grain.y;
        if(max(abs(grain.x-.5),abs(grain.y-.5))>.498)continue;
        vec3 vein=texture(samara,grain).rgb;
        float cut=step(.48,vein.g);
        float fire=(1.-smoothstep(4.,17.,age))*smoothstep(-.27,.38,age);
        vec3 foil=mix(mode==217.?jade:cherry,milk,.22+.57*exp(-abs(age)));
        vec3 stain=mix(foil,mix(indigo,blue,.19*pat),vein.r*.66);
        stain=mix(stain,milk,rim(vein.b-.03,.091)*.86);
        c=mix(c,stain,cut*fire);
        c+=milk*.71*fire*cut*exp(-age*1.03);
    }
}
