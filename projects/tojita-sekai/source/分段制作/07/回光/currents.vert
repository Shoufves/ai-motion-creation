if(kind==264.||kind==265.){
    float t=color.x;
    float age0=8283.52+8.780487805*b-t;
    if(age0< -42.||age0>25.)return vec3(0.,-20000.,0.);
    vec3 drag;
    if(t<8420.)drag=vec3(-.27,.95,.12);
    else if(t<8864.){
        drag=mix(vec3(-.29,.76,.54),vec3(-.53,.83,.17),smoothstep(8562.,8634.,t));
        drag=mix(drag,vec3(-.03,.96,-.27),smoothstep(8620.,8695.,t));
        drag=mix(drag,vec3(.72,.69,.08),smoothstep(8682.,8753.,t));
        drag=mix(drag,vec3(.46,.51,.74),smoothstep(8750.,8829.,t));
    }else{
        drag=mix(vec3(.31,.71,.62),vec3(-.52,.86,.15),smoothstep(8880.,8946.,t));
        drag=mix(drag,vec3(-.19,.69,.69),smoothstep(8944.,8998.,t));
        drag=mix(drag,vec3(.55,.69,.51),smoothstep(9021.,9098.,t));
        drag=mix(drag,vec3(.16,1.,.17),smoothstep(9112.,9169.,t));
    }
    float fold=sin(7.2*st.x+.17*age0+t);
    float plunge=age0*(.93+.12*fold+st.y*.29)+1.45*sin(age0*.43);
    return xyz-normalize(drag)*(plunge*color.y);
}
