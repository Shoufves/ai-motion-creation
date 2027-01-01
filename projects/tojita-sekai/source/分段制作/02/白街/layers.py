"""Cut paint plates for parallax; colour keys only inside hand-bounded regions."""
from white import ART,WORK,np,cv

Y,X=np.mgrid[:941,:1672].astype('f4')
def poly(points):
    a=np.zeros(X.shape,'uint8')
    cv.fillPoly(a,[np.int32(points)],255,cv.LINE_AA)
    return a.astype('f4')/255.
def ramp(a,b,x):
    t=np.clip((x-a)/(b-a),0.,1.)
    return t*t*(3.-2.*t)
def feather(a,s=.64):
    return cv.GaussianBlur(a,(0,0),s)
def write(name,im,a=None):
    if a is not None:im=np.dstack((im,np.uint8(np.clip(a*255+.5,0,255))))
    assert cv.imwrite(str(WORK/(name+'.png')),im)
def prefill(im,alpha,n,dx=0):
    # Repair the reveal strip only; the interiors remain covered when projected.
    mask=np.uint8(alpha>.08)
    mask=cv.dilate(mask,np.ones((3,3),'uint8'))
    if dx:
        edge=1250.+np.maximum(0.,380.-Y)*.6
        sky=cv.remap(im,1078.+.46*(X-1186.),np.minimum(Y,493.),cv.INTER_CUBIC)
        shade=cv.remap(im,1209.+.15*(X-1416.),Y,cv.INTER_LINEAR)
        roof=feather((X>edge).astype('f4'),4.)
        sky=np.uint8(sky*roof[:,:,None]+cv.inpaint(im,mask,3,cv.INPAINT_TELEA)*(1.-roof[:,:,None]))
        im=np.where((mask & (Y<501))[:,:,None]>0,sky,im)
        im=np.where((mask & (Y>=501))[:,:,None]>0,shade,im)
        return im
    return cv.inpaint(im,mask,4,cv.INPAINT_TELEA)

def street():
    im=cv.imread(str(ART/'AvenueWild.png'))
    b,g,r=cv.split(im.astype('f4'))
    # The station is a receding plane, each window left open to the sky.
    bar=poly([(1186,431),(1186,417),(1458,157),(1586,125),(1672,122),(1672,628),
              (1509,616),(1351,607),(1240,577),(1238,430)])
    flowers=poly([(1181,424),(1227,314),(1246,215),(1375,169),(1429,34),(1550,39),
                  (1607,-3),(1672,-3),(1672,690),(1469,642),(1174,619),(1154,500),(1211,438)])
    turf=ramp(8,39,g-b)+ramp(22,57,r-g)*ramp(9,39,r-b)
    flowerEdge=ramp(-18,10,2*g-r-b)*ramp(-15,8,r-b)
    petals=ramp(8,38,r-g)*ramp(0,24,r-b)
    outside=flowers*np.clip(turf+petals*2+flowerEdge,0,1)
    # Arc undersides enclose the vertical posts, not a rectangular sky patch.
    for gap in [
        [(1245,430),(1260,433),(1270,443),(1270,529),(1245,541)],
        [(1290,424),(1331,407),(1355,411),(1363,430),(1363,513),(1290,526)],
        [(1386,381),(1448,347),(1448,486),(1414,491),(1395,533),(1384,534)],
        [(1463,338),(1557,280),(1567,306),(1566,500),(1534,506),(1535,473),(1464,484)]]:
        bar*=1.-poly(gap)
    flora=outside*ramp(600,574,Y)*ramp(51,6,g-r)*ramp(-12,3,r-b)
    canopy=feather(np.maximum(bar,np.maximum(outside*ramp(36,5,b-g),flora)),.55)
    canopy*=np.maximum(bar,ramp(574,535,Y)*ramp(30,15,r-g)+ramp(510,551,Y)*ramp(-11,20,g-b))
    canopy=np.clip(canopy,0,1)
    # Preserve the upper outline and resolve only that region from its old sky.
    cap=poly([(1186,430),(1182,414),(1327,275),(1459,157),(1586,123),(1672,111),(1672,0),(1556,0),(1412,51),(1300,178),(1190,299)])
    canopy=np.maximum(canopy,cap*ramp(0,20,g-b)*ramp(0,13,r-b))
    canopy=np.maximum(canopy,flowers*ramp(34,67,r-g)*ramp(6,24,r-b))
    # The canopy frames the distant town. The visible arches are open,
    # but the seat and the parapet belong to the near plane throughout.
    frame=poly([(1187,431),(1378,239),(1620,114),(1672,116),(1672,669),(1164,604)])
    win=frame*(1.-bar)*ramp(1288,1310,X)*ramp(1567,1524,X)*ramp(512,486,Y)
    canopy=np.maximum(canopy,frame*(1.-win))
    write('Arcade',im,canopy)
    base=im.copy()
    # Cloud and town continue behind the uprights, at a much greater depth.
    sky=cv.remap(im,1090.-.48*(X-1288.),Y+18.,cv.INTER_CUBIC)
    town=poly([(1266,358),(1553,215),(1553,501),(1421,507),(1332,526),(1266,521)])
    base=np.uint8(base*(1.-town[:,:,None])+sky*town[:,:,None])
    # Luminous foliage on the left wall, including the trunk and major forks.
    limb=poly([(39,547),(66,414),(112,332),(109,271),(75,194),(125,200),(140,246),(160,293),(174,282),(183,310),(141,347),(93,417),(62,541)])
    pool=poly([(0,0),(370,0),(389,149),(469,157),(472,304),(379,310),(420,395),(140,393),(86,472),(0,489)])
    leaves=pool*np.maximum(ramp(-28,16,g-b),ramp(83,50,(b+g+r)/3.))
    tree=feather(np.maximum(limb,leaves)*ramp(542,514,Y),.49)
    write('Linden',im,tree)
    base=prefill(base,tree,40)
    # Roots change depth continuously along the diagonal paving joint.
    lower=poly([(0,630),(205,643),(240,595),(626,588),(676,623),(749,555),(1092,538),
                (1107,631),(859,660),(798,770),(547,884),(608,941),(0,941)])
    bright=np.maximum(ramp(-3,16,g-b),ramp(23,55,r-g))
    plants=lower*np.maximum(bright,ramp(199,144,(b+g+r)/3.))
    bed=feather(plants,.66)
    write('Bed',im,bed)
    # Lateral coverage behind the lifting tips, limited to the brick field.
    paving=1130.+130.*np.sin(X*.0067)
    water=cv.remap(im,paving,Y,cv.INTER_CUBIC)
    replace=feather(cv.dilate(bed,np.ones((5,5),'uint8')),1.2)
    base=np.uint8(base*(1.-replace[:,:,None])+water*replace[:,:,None])
    write('Blocks',base)

def canopy():
    im=cv.imread(str(ART/'Upwind.png'))
    b,g,r=cv.split(im.astype('f4'))
    wall=poly([(0,0),(677,0),(613,47),(295,349),(154,475),(0,614)])
    # The fine leaves crossing the painted sky travel with the canopy.
    stems=poly([(0,0),(622,0),(549,84),(614,246),(428,284),(433,452),
                (326,473),(212,554),(183,790),(112,940),(0,941)])
    leaf=np.maximum(stems,ramp(650,568,X)*ramp(564,425,Y))*ramp(-10,20,g-b)
    leaf=np.maximum(leaf,stems*ramp(59,89,r-g)*ramp(605,490,Y))
    matte=feather(np.maximum(wall,leaf),.46)
    write('Canopy',im,matte)
    sky=cv.remap(im,784.+X*.61,Y,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT_101)
    restored=np.uint8(im*(1.-matte[:,:,None])+sky*matte[:,:,None])
    part=ramp(810,697,X)*ramp(643,568,Y)
    restored=np.uint8(restored*(1.-part[:,:,None])+sky*part[:,:,None])
    low=np.uint8((matte>.04)&(Y>570))
    restored=cv.inpaint(restored,cv.dilate(low,np.ones((7,7),'uint8')),5,cv.INPAINT_TELEA)
    write('Vault',restored)

if __name__=='__main__':
    WORK.mkdir(exist_ok=True,parents=True)
    street()
    canopy()
