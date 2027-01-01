uniform sampler2D View;
void sing(inout vec3 c,vec2 p,int id,vec2 pos,float w,float start,float end,float direction,float paper0){
    vec2 v=(p-pos)/w;
    if(max(abs(v.x),abs(v.y))>.54 || f<start || f>=end+5.)return;
    float q=direction<0.?v.x+.29*v.y:v.y+.26*v.x;
    float print=ss(-.11,.034,(f-start+1.)*.34-.65-q)*ss(.7,.37,(f-end)*.27-q);
    float face=glyph(p,id,pos,w);
    float contact=.0;
    vec2 h=vec2(min(.00445,w*.033),0.);
    for(int j=0;j<8;j++){
        vec2 off=rot(float(j)*.785398)*h;
        contact=max(contact,glyph(p+off,id,pos,w));
    }
    if(id==9 || w<.086)face=max(face,glyph(p+vec2(0.,.0016),id,pos,w));
    vec3 dark=vec3(.012,.042,.194);
    vec3 uncoated=vec3(.983,1.,.995);
    vec3 a=mix(dark,uncoated,paper0),b=mix(uncoated,dark,paper0);
    float l=lum(textureLod(View,uv,log2(W/160.)).rgb);
    float conflict=mix(ss(.68,.2,l),ss(.25,.72,l),paper0);
    float hold=.50+.49*conflict;
    c=mix(c,b,contact*print*hold);
    c=mix(c,a,face*print);
}
void main(){
    vec3 c=textureLod(View,uv,0.).rgb;
    vec2 p=(uv-.5)*sz;
    if(f<10391.){
        float bright=ss(10151.,10160.,f);
        sing(c,p,0,vec2(-.739,-.382),.068,10128.,10253.,1.,bright);
        sing(c,p,1,vec2(-.668,-.382),.070,10151.,10256.,1.,bright);
        sing(c,p,2,vec2(-.703,-.27),.154,10180.,10328.,1.,1.);
        sing(c,p,3,vec2(-.548,-.267),.161,10205.,10333.,1.,1.);
        sing(c,p,4,vec2(-.415,-.242),.083,10254.,10372.,1.,1.);
        sing(c,p,5,vec2(-.296,-.25),.146,10298.,10378.,1.,1.);
    }else{
        sing(c,p,6,vec2(-.64,.279),.221,10409.,10512.,-1.,0.);
        sing(c,p,7,vec2(-.488,.276),.116,10426.,10515.,-1.,0.);
        sing(c,p,8,vec2(-.391,.274),.092,10450.,10518.,-1.,0.);
        sing(c,p,9,vec2(.111,.30),.151,10478.,10622.,-1.,1.);
        sing(c,p,10,vec2(.259,.28),.178,10495.,10626.,-1.,1.);
        sing(c,p,4,vec2(.394,.305),.096,10529.,10669.,-1.,1.);
        sing(c,p,11,vec2(.553,.276),.223,10574.,10696.,-1.,1.);
        sing(c,p,12,vec2(.73,.301),.129,10644.,10703.,-1.,1.);
    }
    pixel=vec4(c,1.);
}
