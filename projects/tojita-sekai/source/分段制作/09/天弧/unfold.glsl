if(mode==31 && n>=3){
        vec3 off=world-camera;
        float r=dot(off,right),v=dot(off,down),z=dot(off,gaze);
        float lean=wing*(-.65+.47*shear)+slip*(1.44+.26*shear);
        mat2 spin=mat2(cos(lean),sin(lean),-sin(lean),cos(lean));
        vec2 orig=vec2(r,v);
        vec2 pivot=vec2(.76,-.46)*z;
        vec2 b=spin*(orig-pivot)*vec2(1.+wing*(.49-.31*shear),1.-.14*wing)+pivot;
        b+=vec2(-.46+.12*shear,-.18+.29*shear)*wing*z;
        b+=vec2(.11+.47*shear,-.56-.26*shear)*slip*z;
        world+=right*(b.x-r)+down*(b.y-v);
    }
    if(mode==24 && n>=3){
        vec3 off=world-camera;
        float r=dot(off,right),v=dot(off,down),z=dot(off,gaze);
        vec2 p=vec2(r,v);
        vec2 pivot=z*vec2(-.06,-.29);
        float lean=wing*(-.39+.59*shear)+slip*1.35;
        p.y-=.161*smoothstep(26.,53.,phase);
        float side=mod(float(n-3),2.)-.5;
        mat2 spin=mat2(cos(lean),sin(lean),-sin(lean),cos(lean));
        vec2 b=spin*(p-pivot)*vec2(1.+wing*.38,1.+.32*wing)+pivot;
        b+=z*vec2(-.421+.094*side,.014+.027*shear)*wing;
        b+=z*vec2(-.18+shear*.11,.43-.135*shear)*slip;
        world+=right*(b.x-r)+down*(b.y-v);
    }
