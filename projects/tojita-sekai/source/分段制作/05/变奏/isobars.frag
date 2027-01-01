#version 330
//sky05
//paper
in vec4 paper;
flat in vec4 key;
uniform vec4 ride;
uniform sampler2D frost;
uniform int layer;
out vec4 color;
void main(){
    vec2 p=paper.xy;
    float i=key.x;
    vec4 flake=texture(foil,p*vec2(3.7,1.1)+key.yz);
    vec4 stone=texture(paint,p*vec2(1.8,.8)+key.yz);
    vec4 web=texture(filament,p*vec2(3.,.8)+key.yz);
    float q=p.y+.183*(stone.r-.44)+.207*(flake.a-.55)+.092*(web.b-.45);
    float air=ss(15.,51.,paper.z);
    float lit=.43*stone.g+.31*flake.r+.41*web.g+.17*stone.b-.28*min(q,1.)+.04;
    float mom=ss(i-.9,i+.15,ride.z+.24);
    vec3 dye=mod(i,3.)<1.?signal:copper;
    vec3 col=glacier(lit);
    float light=ss(.0,.25,p.y)*ss(.84,.38,p.y);
    if(layer==0){
        if(q<.139)discard;
        float lines=sin(69.*p.x+13.*p.y+.55*web.g);
        float riser=ss(.6,.03,q+.081*lines-.33*lit);
        float low=ss(.99,.37,q);
        vec3 c=chalk(.45+.61*lit+.04*lines);
        vec3 foot=mix(Prussian,blue,.48*stone.g);
        if(mod(i,4.)==1.)foot=mix(dusk,azure,.67);
        if(mod(i,4.)==2.)foot=beryl(.42+.36*lit);
        col=mix(c,foot,ss(.41,.73,riser+.56*(.56-lit)));
        if(q<.239)col=mix(dye,ice,ss(.52,.91,lit));
        if(q<.19)col=milk;
        if(q>.36&&q<.51+.19*stone.a)col=mix(col,blue,.22+.43*ss(.73,.85,lines));
        if(lit<.56&&low>.22&&i>4.) col=mix(col,Prussian,.44*pin(gl_FragCoord.xy*.0014,.24));
        if(f>5562.&&mod(i,4.)<1.&&q>.12){
            col=lit>.65?milk:lit>.51?dye:lit>.39?blue:chalk(.66+lit*.46);
        }
    }else if(layer==1){
        col=paper.w<.35?dye:ice;
    }else{
        vec2 tc=vec2(p.x,1.-p.y);
        vec4 k=texture(frost,tc);
        if(k.a<.4||abs(tc.x-.5)>.495||abs(tc.y-.5)>.495)discard;
        col=lith(.74*k.r+.32*k.g+.12*stone.b,ink,blue,dye,ice);
        if(k.g>.88)col=ice;
    }
    col=mix(col,mix(milk,fog,.6),air*.91);
    col=mix(col,pale,.51*air*ss(.55,.82,lit));
    if(paper.z>52.+15.*web.b)discard;
    color=vec4(col,1.);
}
