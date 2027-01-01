#version 330
//sky05
//paper
in vec2 screen;
uniform vec4 cam,ride;
uniform int page;
out vec4 color;
void main(){
    vec2 p=rot(-cam.z)*(screen-cam.xy);
    float t=ride.y,n=ride.z;
    vec2 tc=p*.224+vec2(.42+.034*t,.61-.0021*ride.x);
    vec4 a=texture(filament,tc),b=texture(paint,tc+.16*a.br);
    vec3 paper=lightroom(p*.4+.34);
    float g=.53*a.g+.21*a.a+.21*b.r+.13*b.b;
    float axis=page==0?p.x-.25*p.y:p.y+.16*p.x;
    float line=axis+.116*sq(p.x)-.23*(a.b-.5)+.078*(b.r-.43);
    float d=length(p);
    vec3 field=mix(chalk(g),glacier(.1+.68*g),ss(.6,.02,abs(line)+.03));
    vec3 c=mix(paper,field,ss(.74,.34,abs(line)+.18*(g-.45)));
    if(page==0){
        float j=floor(ride.w+.13);
        float half0=dot(p,vec2(.62,.97));
        float circle=d-.53-.079*n;
        if(j==1.||j==3.)c=mix(paper,blue,ss(.02,.0,circle));
        if(j==2.)c=mix(paper,Prussian,ss(.02,.0,circle)*ss(-.022,.01,half0));
        if(j==2.&&circle<.0&&abs(half0)<.034)c=signal;
        if(j==4.)c=mix(azure,paper,ss(-.02,.01,half0));
        if(abs(circle)<.026&&j>0.)c=milk;
        c=core(p,c,.15,.18,.03);
    }else{
        float j=ride.w;
        vec3 tail=lith(.47*g+.35*ss(.5,.08,abs(line)),dusk,blue,pale,china);
        c=mix(c,tail,ss(.57,.07,abs(line)));
        c=mix(c,paper,ss(.44,.93,abs(line))*.9);
        float r=(.114+.014*n-.076*t)/(1.-.779*j*j);
        float q=d/r;
        float v=dot(p,vec2(.33,.59))/r;
        vec3 body=mix(Prussian,glacier(.3+.25*g+.38*v),ss(-.2,.4,v));
        body=mix(body,ice,ss(.76,.99,q-.39*v+.23*g-.2));
        c=mix(c,body,ss(1.02,.994,q));
        c=mix(c,ice,ss(.06,.0,abs(q-.981)));
        c=mix(c,ice,ss(.061,.013,abs(p.x*.61+p.y)/r)*ss(1.67,.39,q)*j);
        c+=vec3(.03,.19,.27)*exp(-abs(q-1.)*3.4);
    }
    color=vec4(c,1.);
}
