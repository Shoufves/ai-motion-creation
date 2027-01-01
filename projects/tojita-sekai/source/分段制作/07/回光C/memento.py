"""The little finger lies on the far side, behind the ring finger. Extend the
shadow of the folded lapel over the smaller skull. No head or hand moves."""
from site07 import *

def matte(shape,coords,soft=.5):
    m=np.zeros(shape,'uint8')
    cv.fillPoly(m,[np.asarray(coords,np.int32)],255,cv.LINE_AA)
    return (cv.GaussianBlur(m,(0,0),soft).astype('f')/255.)[:,:,None]

def cloth():
    a=rgb(ART/'Absence.png')
    assert a.shape[:2]==(941,1672)
    h,w=a.shape[:2]
    # Match the three original phalanges, then foreshorten from the distant
    # metacarpal, under the ring finger. Direct light hits the top edges only.
    patch=matte((h,w),[(887,260),(881,256),(866,256),(850,268),(831,278),
        (798,289),(791,295),(789,302),(782,303),(777,313),(758,336),
        (747,343),(744,354),(737,364),(733,376),(734,380),(729,385),
        (724,401),(719,426),(722,432),(728,430),(740,415),(743,404),
        (747,390),(748,382),(755,370),(764,364),(789,329),(810,318),
        (842,304),(886,273)])
    model=cv.getAffineTransform(np.float32([[878,263],[791,301],[723,428]]),
                                np.float32([[866,256],[782,278],[688,389]]))
    fg=cv.warpAffine(a,model,(w,h),flags=cv.INTER_CUBIC)
    shade=cv.warpAffine(patch,model,(w,h))[:,:,None]
    mask=matte((h,w),[(638,386),(684,431),(721,396),(737,365),(745,344),(757,336),
         (781,304),(791,301),(796,292),(819,286),(852,267),(870,257),(929,259),
         (967,207),(698,194)],.62)
    col=fg.astype('f')*np.float32([.84,.86,.906])+np.float32([6,5,5])
    a=a+(col-a)*mask*shade
    # A reclining sleeve blocks direct light from the collar recess.
    m=matte((h,w),[(1362,548),(1373,461),(1412,407),(1469,357),(1523,335),
         (1541,388),(1565,452),(1543,484),(1513,500),(1455,517),(1388,540)],8.)
    green=a[:,:,1]-a[:,:,0]
    m*=1.-np.clip((green-2.)/19.,0.,1.)[:,:,None]
    a=a+(np.float32([26,41,77])+.21*a-a)*m*.94
    return np.clip(a,0,255).astype('uint8')

def thaw():
    a=rgb(ART/'Thaw.png')
    clean=a.copy()
    # Keep the icicle, detach and animate just the water beneath it.
    brush=np.zeros(a.shape[:2],'uint8')
    cv.ellipse(brush,(406,659),(11,17),0,0,360,255,-1)
    clean=cv.inpaint(clean,brush,5,cv.INPAINT_TELEA)
    drop=matte(brush.shape,[(405,645),(409,653),(413,661),(411,667),(407,670),(402,668),
         (400,662),(403,654)],.58)
    rho=np.zeros((40,32,4),'uint8')
    rho[:,:,:3]=np.uint8(a[639:679,390:422]*drop[639:679,390:422])
    rho[:,:,3:]=np.uint8(drop[639:679,390:422]*255)
    return clean,rho

def last_watch():
    src=rgb(ART/'Remnant.png')
    assert src.shape==(941,1672,3)
    # Thumb is behind the radial edge of the right hand. Articulate it at the
    # trapezium, MCP and IP joints, borrowing the same lit bone and joint paint.
    dst=src.astype('f')
    def one_bone(points,start,end,left,right,thickness):
        nonlocal dst
        start,end,left,right=map(lambda p:np.array(p,'f'),(start,end,left,right))
        def axes(delta,scale):
            return np.stack((delta,scale*np.array([-delta[1],delta[0]])/np.linalg.norm(delta)),1)
        mat=axes(right-left,thickness) @ np.linalg.inv(axes(end-start,1.))
        M=np.hstack([mat,(left-mat@start)[:,None]])
        alpha=matte(src.shape[:2],points,.42)
        edge=cv.warpAffine(alpha,M,(1672,941),flags=cv.INTER_CUBIC)[:,:,None].clip(0,1)
        tissue=cv.warpAffine(src,M,(1672,941),flags=cv.INTER_CUBIC)
        shade=cv.GaussianBlur(np.roll(edge,(2,3),(0,1)),(0,0),1.4)[:,:,None]
        dst*=1.-.64*shade
        dst+=(tissue*np.float32([.79,.79,.86])-dst)*edge
    one_bone([(469,493),(474,490),(479,493),(485,505),(505,539),(506,546),(501,547),
      (498,551),(492,547),(481,514),(471,506)],(477,496),(498,546),(470,478),(510,505),1.)
    one_bone([(494,556),(499,549),(503,548),(508,555),(507,566),(511,591),(509,596),
       (503,595),(499,588),(499,570)],(500,551),(506,593),(510,506),(529,531),1.)
    one_bone([(475,631),(480,634),(476,643),(466,656),(462,655),(460,652),(466,636)],
            (474,634),(463,654),(529,532),(526,554),1.18)
    hold=matte(src.shape[:2],[(397,442),(463,449),(474,477),(474,483),
            (481,493),(484,500),(505,538),(517,592),(436,592)],.52)
    return np.rint(dst+(src-dst)*hold).astype('uint8')

def cannon():
    # Move the original brush-painted meltwater from the upper bore to its lower left lip.
    a=rgb(ART/'Bastion.png')
    assert a.shape[:2]==(819,1920)
    brush=np.zeros(a.shape[:2],'uint8')
    cv.fillPoly(brush,[np.int32([(1079,193),(1086,265),(1082,284),(1091,294),
            (1105,289),(1104,271),(1099,262),(1109,219)])],255)
    clean=cv.inpaint(a,brush,5,cv.INPAINT_NS)
    mask=matte(brush.shape,[(1077,170),(1087,224),(1093,264),(1096,264),
                            (1106,188),(1092,175)],.73)
    x,y=1094,262
    mask=cv.resize(mask[y-82:y+1,x-34:x+34],(42,48),interpolation=cv.INTER_AREA)[:,:,None]
    mask*=np.clip((np.arange(48)[:,None,None]+1.)/14.,0,1)
    tip=cv.resize(a[y-82:y+1,x-34:x+34],(42,48),interpolation=cv.INTER_AREA)
    dst=clean[342:390,684:726]
    dst[:]=np.rint(dst+(tip.astype('f')-dst)*mask)
    drop=matte(brush.shape,[(1094,262),(1099,273),(1101,281),(1099,286),
          (1096,288),(1091,288),(1088,285),(1087,279),(1089,274)],.57)
    return clean,np.dstack((a[256:296,1078:1110]*drop[256:296,1078:1110],255*drop[256:296,1078:1110])).astype('uint8')

if __name__=='__main__':
    a=cloth()
    Image.fromarray(a).save(TEMP/'AbsenceStudy.png')
