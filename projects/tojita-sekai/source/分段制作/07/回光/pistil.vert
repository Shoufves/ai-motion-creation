if(kind==260.||kind==261.){
    float tick=8283.52+b*8.780487805;
    if(tick<8832.||tick>8897.)return vec3(0.,-20000.,0.);
    float j=color.x;
    float x=st.x,y=st.y;
    float press=smoothstep(8841.,8846.,tick);
    float release=smoothstep(8862.1,8872.-2.4*cos(j*2.3),tick);
    float away=smoothstep(8862.4,8870.,tick);
    float a0=3.141593/3.*j+.905;
    float tilt=cos(2.07*j);
    float depth=kind==260.?98.:(j==4.?237.:j==3.?133.:j==2.?42.:57.);
    float s0=depth/.705;
    vec2 q;
    float dz;
    if(kind==260.){
        q=vec2(x,y)*.514;
        q=R(q,.092*release+.12*(1.-press)*tilt);
        vec2 hinge=vec2(cos(a0),sin(a0));
        q+=hinge*(.135*(1.-press)+(.32+.145*tilt+.16*length(q))*release);
        q.y+=.13*tilt*(1.-press)+.063*release;
        dz=depth*((1.-press)*(.32+.53*length(q))-.38*release*(.7+.68*tilt)+.45*release*sin(a0)*length(q));
    }else{
        float seed=1.-smoothstep(8846.+mod(j,3.)*2.,8852.+mod(j,3.)*2.,tick);
        float side=mod(j,2.)<.5?-1.:1.;
        float up=j<2.5?1.:-1.;
        float flip=smoothstep(8861.6+2.1*j,8864.8+3.1*j,tick);
        vec2 p=R(vec2(.44*(x+1.),.284*y),-.22+side*.22*seed+.58*flip*tilt);
        q=vec2(side*(.255+p.x),up*(.304+p.y));
        q+=vec2(side*(j<2.5?.46:-.072),up*(j==4.?-.143:.11))*flip;
        dz=depth*(.12*seed-(j>2.5?.032:.48)*away+.28*flip*x*tilt);
    }
    return xyz+Xn*(depth+dz)+Xr*q.x*s0+Xh*q.y*s0;
}
