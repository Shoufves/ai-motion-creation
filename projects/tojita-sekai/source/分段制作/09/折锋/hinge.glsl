float ease0(float a,float b,float x){x=clamp((x-a)/(b-a),0.,1.);return x*x*(3.-2.*x);}
float rng0(float b){return fract(sin(34.*floor(b)+3.166)*4167.56);}
float wear(float x){return mix(rng0(x),rng0(x+1.),fract(x))-.5;}
float tag(float y){
    return .13*wear(y*4.7)+.088*wear(y*9.7)+.058*wear(y*23.)+
      .037*wear(y*65.3)+.021*wear(y*153.1)+.012*wear(y*401.);
}
vec2 seamAt(float y,float dir){
    float s=max(.0,1.-abs(y));
    float arc=min(1.,s*(y<0.?8.3:10.));
    float saw=tag(y*dir-.095*dir);
    float head=.31-.7*ease0(-.97,1.,y);
    float drag=ease0(10787.,10837.,f+26.*y);
    float pull=ease0(10843.,10914.,f-18.*y);
    float L=max(-1.015+.124*abs(y),max(-.898-1.77*(y+.401),-.987+.64*(y-.29)));
    float R=min(1.028-.063*abs(y),min(.61+.669*(y+.851),1.033-1.724*(y-.196)));
    float jaw=max(.0,1.-abs(y+.091)*3.97);
    R+=.097*max(.0,1.-6.2*abs(y+.52))-(.382-.207*pull)*jaw;
    R-=.103*ease0(.15,.041,abs(y-.401));
    L+=.126*max(.0,1.-5.1*abs(y+.507))-.184*max(.0,1.-3.851*abs(y+.183));
    L+=.195*ease0(.219,.033,abs(y-.401))-.101*drag*ease0(.37,.057,abs(y-.44));
    L-=.131*max(.0,1.-abs(y+.003)*12.);
    R+=.145*ease0(.17,.056,abs(y-.413));
    L-=.139*pull*ease0(.31,.037,abs(y+.46));
    float edge0=dir<0.?L:R;
    float tearzone=dir<0.?ease0(.88,.4,abs(y-.02)):ease0(.7,.22,abs(y-.27));
    float plate=dir<0.?ease0(.877,.096,abs(y+.179)):ease0(.631,.11,abs(y-.245));
    if(dir>0.)plate+=.347*ease0(.338,.072,abs(y+.46));
    float outer=mix(head,edge0,arc)+arc*(.045*sin(16.6*y+dir)+saw*(1.18-.38*tearzone));
    float curl=arc*(.022+plate*(dir<0.?.267:.156))*(1.0+.14*sin(9.6*y));
    return vec2(outer,curl);
}
vec3 foldPoint(float y,float dir,float u,out vec3 wet){
    vec2 seam=seamAt(y,dir);
    float depth=seam.y;
    float start=dir<0.?10791.+29.*y:10838.-43.*y;
    float tense=ease0(start,start+104.,f);
    float pre=dir<0.?1.03:.0;
    float catch0=ease0(10626.,10746.,f)*ease0(.79,.091,abs(y+.35));
    float strain=ease0(.56,.01,abs(y-.194))*ease0(10745.,10793.,f);
    float angle=pre+.235*sin(4.1*y-dir)+.18*catch0+.27*strain+(dir<0.?1.27:1.97)*tense;
    angle+=dir<0.?.14*y:-.18;
    angle+=.146*sin(12.*y+dir)+.27*ease0(10900.,10941.,f);
    float r=.49+.14*cos(y*4.1-dir)+.11*y;
    float p=min(u,r),q=max(u-r,0.);
    float axis=angle-.37;
    float line=axis+.65*r+.932+.096*dir+.096*sin(6.*y);
    float x=seam.x-dir*depth*((sin(axis+p*.65)-sin(axis))/.65+(sin(line+q*1.24)-sin(line))/1.24);
    float z=depth*((cos(axis)-cos(axis+p*.65))/.65+(cos(line)-cos(line+q*1.24))/1.24);
    float vy=y*1.135+.136*depth*u*(-.38+dir*y);
    wet=vec3(seam.x-dir*depth*u,y*1.135,u>r?line+q*1.24:axis+.65*p);
    return vec3(x,vy,-z);
}
