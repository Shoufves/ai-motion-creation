if(kind==262.||kind==263.){
    float df=(8283.52+b*8.780487805)-color.x;
    if(df< -39.||df>18.)return vec3(0.,-20000.,0.);
    float stride=clamp(df,-17.,9.);
    float amp=color.x<8370.?1.05:color.x<8837.?2.83:5.13;
    return a+vec3(amp*.72*color.y*stride*sin(st.x*2.37+.24*stride),-amp*stride,
                  -amp*.92*stride*(.78-st.x)*(color.z<2.?1.:-1.));
}
