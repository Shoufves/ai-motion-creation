"""The two new gates inhabit the original 05 perspective and depth clock."""
import veil
import orbit_b
from veil import read, revise, register, HERE, V, FIVE


def install(s):
    import zenith05 as zen
    import moderngl as gl
    orbit_b.install(s)
    old = zen.paint
    ink = read(FIVE/'zen_ink.glsl')
    def src(path):
        return read(path).replace('//ink', ink)
    flat = src(FIVE/'zen_plane.vert')
    # Re-use the physical leaf model of F6128. The first gate splits into fans;
    # after the paper stop the branches roll inward around a banked axis.
    fronds = revise(src(FIVE/'zen_leaves.vert'), [
        ('uniform int row;', 'uniform int row; uniform vec4 reach;'),
        ('float seed=i+float(row)*83.61;', 'float seed=i+float(row)*83.61+reach.w;'),
        ('91.*i/count-1.', '171.*i/count-1.'),
        ('float rot=i*2.39996+c*.96+z*.076+clock.y*.121;',
         '''float rot=i*2.39996+c*.96+z*.076+clock.y*.121;
    rot=reach.x+reach.y*rot+.14*sin(.42*z+.51*i);
    float axis=.24+reach.x+.073*z;
    if(mode==4) rot-=.143*sin((rot-axis)*4.);
    else rot+=.21*sin(rot*2.+.7*axis);'''),
        ('float pluck=clock.w;', '''w*=row==0?1.18:row==1?1.07:1.1;
    if(mode==6 && row>0)w*=1.-.51*exp(-.049*(z-107.)*(z-107.));
    float pluck=clock.w;'''),
        ('float forward=z-clock.x;', 'float forward=z-clock.x-reach.z;'),
        ('p+=vec2(.51*sin(z*.109)-.15, .26*sin(z*.17)-.47);',
         '''p+=vec2(.58*sin(z*.109)-.21, .49*sin(z*.17)-.42);
    if(mode==6){p=spin(-.47)*vec2(p.x*1.14,p.y*.84);}'''),
    ])
    material=revise(src(V/'day_leaves.frag'),[
        ('vec3 edge=dye.w>.76?poppy:dye.w>.43?mint:silk;',
         '''vec3 edge=dye.w>.77?mix(mint,jade,.34):dye.w>.35?silk:cobalt;'''),
        ('if(row==0)col=(dye.y>.5?edge:ice);',
         '''if(row==0){
        col=(dye.y>.48?edge:ice);
        if(dye.y>.94 && dye.w>.59)col=cobalt;
        if(dye.y>.86 && dye.w<.25)col=mix(silk,mint,.46);
    }'''),
        ('if(dye.w<.25&&v>.18&&v<.76&&fract(u*16.)>.11)discard;',
         '''if(dye.w<.22&&v>.18&&v<.76&&fract(u*17.)>.13)discard;
        if(dye.w>.65 && row==2 && v>.69 && v<.84)col=cobalt;
        if(row==2 && v>.14 && v<.22 && dye.z<.56)col=ice;'''),
        ('if(mode==3)col=mirror>.19?ice:silk;', ''),
        ('mix(ink,cobalt,.55+coat)', 'mix(midnight,cobalt,.25+.53*coat)'),
        ('color=vec4(mix(col,silk,.28*smoothstep(29.,63.,uvw.z))+.052*(brush.r-.5),1.);',
         '''if(row!=0){
        if(abs(v-.255)<.029 && dye.x>.32)col=ink;
        if(row==2 && dye.z>.23){
            if(v>.742 && v<.801)col=midnight;
            if(v>.666 && v<.705)col=cobalt;
            if(v>.81)col=ice;
        }
        if(row==1 && dye.z<.29 && v>.52 && v<.69)col=ink;
        if(row==2 && dye.x<.43 && abs(v-.427)<.071)col=cobalt;
    }
    float distant=smoothstep(12.,42.,uvw.z);
    vec3 away=col.g>.58?ice:mix(cobalt,silk,.21);
    float retreat=mode==6?smoothstep(6268.,6279.,f)*(1.-smoothstep(6285.,6295.,f)):0.;
    vec3 leafTone=row==0?ice:mix(silk,ice,.35+.49*dye.w);
    away=mix(away,leafTone,retreat*.83);
    color=vec4(mix(col,away,(.64+.29*retreat)*distant)+.041*(brush.r-.5),1.);'''),
    ])
    register(s,'zen_frond',material,fronds)
    sky=revise(src(V/'day_sky.frag'),[
        ('float r=length(p);', '''p=spin(mode==6?-.55+.31*fold.x:.16+.17*clock.y)*p;
    float r=length(p);'''),
        ('if(mode==2||mode==3)', 'if(mode>=2)'),
        ('-.08*clock.y', '-.045*clock.y'),
        ('float k=abs(p.y-.19+.43*p.x-.23*p.x*p.x-.31*t+.091*wood.g);',
         '''float k=abs(p.y-.19+.33*p.x-.174*p.x*p.x-.31*t+.091*wood.g);
    if(mode==6)k=abs(p.y-.027+.53*p.x+.094*p.x*p.x-.35*t+.087*wood.g);'''),
    ])
    register(s,'zen_cloudbank',sky,flat)
    for key in ('arbour', 'feather','xylem'):
        register(s,'zen_'+key,src(HERE/(key+'.frag')),src(HERE/(key+'.vert')))
    register(s,'zen_compass',src(HERE/'compass.frag'),flat)
    # Preserve the original local pulses but give their fast edges a common ink.
    tide=revise(src(FIVE/'zen_tide.frag'), [
        ('if(b>.91){','if(b>.91){discard;'),
        ('float a=line.x,b=line.y,c=line.z;', 'float a=line.x,b=line.y,c=line.z; if(a<.48)discard;'),
        ('phase.x==0.?mint:phase.x==1.?cherry:silk', 'phase.x==0.?jade:phase.x==1.?silk:ice'),
        ('phase.x==0.?cobalt:phase.x==1.?poppy:jade', 'phase.x==0.?cobalt:phase.x==1.?ink:azureIce'),
        ('vec3 tint=', 'vec3 azureIce=mix(cobalt,mint,.39); vec3 tint='),
    ])
    register(s,'zen_tide',tide,src(FIVE/'zen_tide.vert'))
    wind=revise(src(FIVE/'zen_wind.frag'),[
        ('float x=local.x,y=local.y;', 'float x=local.x,y=local.y; if(edge.y<.67)discard;'),
        ('if(edge.x<.31&&fract(x*58.)<.4)discard;', 'if(edge.x<.21 && fract(x*16.)<.43)discard;'),
        ('?poppy:mint', '?mix(cobalt,silk,.24):mix(silk,mint,.64)'),
        ('mix(cherry,dye,h)', 'mix(ice,dye,h)'),
    ])
    register(s,'zen_wind',wind,src(FIVE/'zen_wind.vert'))
    rim=revise(read(V/'ingress.frag'), [
        ('vec3 dye=side<0.?mint:rose;', '''vec3 dye=side<0.?mint:rose;
        if(section>1)dye=side<0.?mix(pale,mint,.35):blue;'''),
        ('vec3 rim=section==1?blue:night;', 'vec3 rim=section==1?blue:mix(blue,night,.46);'),
        ('float feather=(v-', 'if(section>1)continue;\n        float feather=(v-'),
        ('float signet=section==1?.0:s(.62,.528,sun0);', 'float signet=0.;'),
        ('strip=mix(strip,milk,signet);', '''if(section>1)strip=mix(strip,milk,.87*step(.44,marble.r+.1*brush));
        strip=mix(strip,milk,signet);'''),
    ])
    register(s,'ingress',rim)

    def paint(stage, name, p, nx=1, ny=1, strips=False):
        mode=p.get('mode',0)
        if mode not in (4,6):
            return old(stage,name,p,nx,ny,strips)
        if name=='sky':
            return old(stage,'cloudbank',p)
        if name=='rain':
            return
        if name!='stars':
            return old(stage,name,p,nx,ny,strips)
        if p['group']!=0:
            return
        frame=stage.frame
        if mode==4:
            reach=(-.27,1.,22.83,3.4)
        else:
            reach=(1.44,-1.,13.52,88.4)
        # Preserve the original z and lens centre; the paper angle is not a
        # radial expansion of the scenery after release.
        q=dict(p,reach=reach,aim=(*p['aim'][:3],0.))
        stage.sheet(True)
        old(stage,'arbour',q,128,2*12*10,True)
        for row,n in enumerate((146,71,49)):
            old(stage,'frond',dict(q,row=row,count=float(n)),96,n*2,True)
        stage.sheet()
        if frame<6281:
            stage.c.enable(gl.BLEND)
            stage.c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            try:
                old(stage,'compass',q)
            finally:
                stage.c.disable(gl.BLEND)
        stage.sheet(True)
        old(stage,'feather',q,112,2*37,True)
        old(stage,'xylem',q,322,2*8,True)
        stage.sheet()
    zen.paint=paint


if __name__=='__main__':
    veil.orbit=install
    veil.engine=orbit_b.oversampled
    veil.main()
