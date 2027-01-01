"""Sung impressions and their two spatial crossings. Absolute 30 fps song frames."""
from math import sin, cos, pi, exp
import numpy as np

# First substantive impression (~half-density), lead-in frames, exclusive release.
SCORE=(
    ((7454,14,7683),(7480,10,7686),(7500,6,7690),(7538,8,7693),(7575,6,7704)),
    ((7726,12,7971),(7761,10,7974),(7797,6,7978),(7833,8,7981),(7860,6,8003)),
)
DATES=[(name,line[0][0]-line[0][1],line[-1][2]) for name,line in zip(('Hoshi','Umi'),SCORE)]

def field(s,char):
    from carve import NAMES, OUT, cv
    # Keep the original outline; pad before computing signed distances to protect projecting serifs.
    key='$'+char
    if key not in s.texture:
        path=OUT/(NAMES[char]+'_mask.png')
        b=cv.imdecode(np.fromfile(path,'u1'),-1)[:,:,3]
        a=np.pad((b>=128).astype('u1'),160)
        sd=cv.distanceTransform(a,cv.DIST_L2,5)-cv.distanceTransform(1-a,cv.DIST_L2,5)
        sd-=.5*np.sign(sd)
        t=s.c.texture((a.shape[1],a.shape[0]),1,sd.astype('f4').tobytes(),dtype='f4')
        t.repeat_x=t.repeat_y=False
        t.build_mipmaps()
        s.texture[key]=t
        s.asp[key]=1.
    return key

def settle(t):
    x=min(1.,max(0.,t))
    return x*x*(3.-2.*x)

def expose(s,f,only=None):
    from atelier import gl
    from carve import LINES
    k=int(f>=7714)
    cues=SCORE[k]
    if not DATES[k][1]<=f<DATES[k][2]:return
    line=LINES[k]
    if 7792<=f<7844:
        from rupture import split
        opened,_,_,_,gap=split(f)
        s.prog['fracture'].value=gap,opened
    else:
        s.prog['fracture'].value=(5. if f>=7844 else 0.),0.
    s.sheet()
    s.c.enable(gl.BLEND)
    s.c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE_MINUS_SRC_ALPHA
    try:
        for i in (0,1,2,3,4):
            cue,lead,leave=cues[i]
            if cue-lead<=f<leave and only in (None,i):
                sing(s,line[i],k,i,f,cue,lead,leave)
    finally:
        s.c.disable(gl.BLEND)
        s.c.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA

def gate(f):
    from atelier import out,soft,roll
    beat=out(f,7510.6,7520,2.7)
    dive=soft(f,7517,7537)
    size=(1.13+.21*beat)*exp(1.26*roll(f,7512,7524,2.3)+2.33*roll(f,7524,7539,1.63))
    # Largest enclosed pocket of the unpadded "koe" mask (1461,1567) / 2048.
    focus=(.656-.306*beat-.41*dive,-.292+.16*beat+.223*dive)
    return size,focus,beat,dive

def stellar(f):
    from atelier import out,soft
    h=out(f,7440,7455,3.1)
    tuck=soft(f,7466,7493)
    return -.917*h-.233*tuck,.042+.121*tuck,1.43-.47*tuck

def tide(f):
    from atelier import out,soft
    fall=out(f,7721,7734,2.)
    shift=soft(f,7746,7773)
    return -.97-.18*shift,.15+.067*fall+.073*shift,1.295-.33*shift

def ribbon(f):
    from atelier import out,roll,soft
    k=out(f,7580.6,7593,2.5)
    a,b,c=(out(f,n-.5,n+10,2.65) for n in [7594,7607,7621])
    tuck=soft(f,7633,7649)
    u,v,w,h=(out(f,n-.5,n+10,2.45) for n in [7651,7664,7678,7691])
    size=.69+1.38*k+.18*a-.37*b+.52*c-.64*tuck+.72*u+1.94*v+4.1*w+7.9*h
    x=1.019-.85*k-.36*a+.29*b-.27*c+.18*tuck
    y=-.019+.014*k+.055*a-.058*b-.02*c+.086*tuck
    angle=9*k-16*a+11*b-2*c-2*tuck-19*u+23*v-7*w+3*h
    # Follow the rounded lower return to its horizontal tangent. The city rides on the stroke.
    th=angle*pi/180.
    ax=size*(.146*u+.037*v-.028*w-.037*h)
    ay=size*(-.163*u-.112*v-.038*w-.022*h)
    return x-ax*cos(th)+ay*sin(th),y-ax*sin(th)-ay*cos(th),size,angle

def sing(s,ch,k,i,f,cue,lead,leave):
    from atelier import out,soft,cut,roll,T,Y,Z,S
    from rupture import split
    age=(f-cue+lead)/30.
    opening=max(0.,min(1.,.55+(f-cue)*(.55/lead if f<cue else .45/12.)))
    ink=settle((leave-f-.1)/17.)
    phase=2*pi*(4.48*age+.021*sin(4.65*age))+.22*i
    wave=.72*sin(phase)+.28*sin(phase*1.36+.36*i)
    weight=(.54+.16*sin(3.1*age+i)) if i!=4 else 1.25+.51*sin(age*3.6)
    dx=.00132*weight*cos(phase*.93)
    dy=.00187*weight*wave
    def print_at(x,y,size,angle=0.,variant=0,force=0.,side=0.,ratio=1.,ink=ink,style=0.):
        if ink<=.001:return
        s.prog['portal'].value=variant,force,side,size
        s.prog['scribe'].value=style,ratio
        args=dict(mode=21,second='district' if variant==3 else '@Glaze',
                  prop=(opening,ink,size*540.,float(k)),fx=(weight*wave,age,float(i),0.))
        tone='040d32 154299 7bdeef f7fff9'
        if variant==2:
            s.flat(field(s,ch),0,0,32/9,tone,height=2.,**args)
        else:
            tr=T(x+dx,y+dy)@Z(angle+.066*weight*sin(phase*.87))@S(ratio*size*1184/2048,size*1184/2048)
            s.draw(field(s,ch),tr,tone,**args)

    if i<=2 and not k:
        if f>=7538:return
        w,(gx,gy),beat,dive=gate(f)
        if i==2:
            turn=-3.3+6.7*beat-3.4*dive
            a=turn*pi/180.
            px,py=w*.21338,-w*.26514
            print_at(gx-px*cos(a)+py*sin(a),gy-px*sin(a)-py*cos(a),w,turn,1,beat)
        else:
            x,y,size=stellar(f)
            if i==1:x,y,size=-.306,-.085,.333
            m=1.+.065*beat+.44*roll(f,7513,7527,2.1)
            print_at(x*m-.33*beat-2.1*roll(f,7513,7527,2.),y*m+.09*beat,size*m,3.*dive)
    elif i<=2:
        if f>=7844:return
        a,b,h,j,gap=split(f)
        if i==2:
            w=1.235+.16*out(f,7804.6,7814)+.87*b+1.58*h+1.32*j
            for direction in (-1,1):
                print_at(.196,-.008,w,0.,2,a,direction)
        else:
            x,y,size=tide(f)
            if i==1:x,y,size=-.639,-.382,.337
            print_at(x-gap*1.37,y-.084*gap,size*(1.+.17*b),angle=7.5*b)
    elif not k and i==3:
        if f<7594:
            breath=soft(f,7548,7568)
            exit=out(f,7580.6,7593,2.)
            print_at(1.256-.876*breath-2.53*exit,.232-.252*breath+.27*exit,
                     .52+.02*breath+.14*exit,-5.+5.*breath,ink=1.-exit*.65)
    elif not k:
        x,y,size,angle=ribbon(f)
        # The first sustained note is a moving skyline printed in the final stroke.
        for d in (3,2,1):
            echo=soft(f,7583+d,7597+d)*(1.-soft(f,7660-d,7682-d))
            if echo>0:
                print_at(x-.089*d*echo,y-.081*d*echo,size,angle,4,echo,d,ink=.72*echo)
        print_at(x,y,size,angle,3,soft(f,7580,7596),ink=1.)
    elif i==3:
        enter=soft(f,7832,7849)
        slip=soft(f,7887,7907)
        print_at(.709+.61*enter+.17*slip,.435+.06*enter+.22*slip,
                 .344+.094*enter,ink=1.-slip)
    else:
        pinch=soft(f,7888,7923)
        final=soft(f,7937,7999)
        x=1.322-.134*pinch-.55*final
        y=-.116+.722*pinch-.054*final
        size=.623+.06*soft(f,7860,7878)-.31*pinch-.24*final
        print_at(x,y,size,-7.*pinch+7.*final,5,pinch,ink=1.-soft(f,7975,8003))

def layer(s,f,only=None):
    s.frame=f
    s.fbo.use()
    s.fbo.clear(0.,0.,0.,0.,depth=1.)
    expose(s,f,only)
    s.c.copy_framebuffer(s.out,s.fbo)
    rgba=np.frombuffer(s.out.read(components=4,alignment=1),np.uint8).reshape(s.dims[::-1]+(4,))[::-1].copy()
    use=rgba[:,:,3]>0
    px=rgba[use].astype(np.uint16)
    den=px[:,3:4]
    rgba[use,:3]=np.minimum(255,(px[:,:3]*255+den//2)//den)
    rgba[~use,:3]=0
    return rgba
