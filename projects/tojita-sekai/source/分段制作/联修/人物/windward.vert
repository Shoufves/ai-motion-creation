#version 330
//sky05
in vec2 st;
uniform vec4 stand;
uniform int kind;
out vec2 uv;
void main(){
    uv=st;
    vec2 p=st*vec2(1536.,1024.);
    float x=p.x-(kind==0?654.:738.);
    float y=p.y;
    float t=stand.w;
    float width=kind==0?.633:.582;
    float tips=ss(182.,745.,x)*ss(720.,530.,y);
    float back=sin(2.36*t-.008*x+.005*y)+.51*sin(3.41*t-.014*x-.009*y);
    float lift=ss(600.,368.,y)*ss(40.,320.,x);
    float air=(38.*back+16.*sin(1.8*t+.005*y-1.68))*tips+9.*lift*sin(2.1*t-.011*x);
    float speed=sin(1.62*t+.006*y-.004*x);
    float sweep=ss(145.,454.,-x)*ss(485.,300.,y);
    float shoulder=ss(365.,491.,y)*ss(685.,493.,y);
    float head=ss(440.,128.,y);
    x=x*(width+(kind==0?.039:.066)*head)+.37*max(0.,x-217.)*ss(765.,583.,y)+tips*speed*17.;
    y+=air+10.*sweep*sin(2.29*t+.021*x)-33.*tips;
    y+=shoulder*(8.*ss(56.,163.,-x)+6.*ss(63.,166.,x));
    if(kind>=1){
        y+=53.*ss(494.,8.,y)-18.*ss(665.,956.,y)+18.*ss(990.,1024.,y);
        y+=8.*ss(440.,487.,y)*ss(651.,506.,y)*ss(46.,143.,abs(x));
    }
    if(kind==2){
        x=(p.x-738.)*.582;
        y=p.y+shoulder*(8.*ss(56.,163.,-x)+6.*ss(63.,166.,x));
        y+=8.*ss(440.,487.,y)*ss(651.,506.,y)*ss(46.,143.,abs(x));
        y+=-18.*ss(665.,956.,y)+18.*ss(990.,1024.,y);
    }
    vec2 v=vec2(x,(y-1024.)*.762)*stand.z+stand.xy;
    gl_Position=vec4(v.x/960.-1.,1.-v.y/540.,0.,1.);
}
