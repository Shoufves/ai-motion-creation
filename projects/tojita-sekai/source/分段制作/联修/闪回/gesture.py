"""Open hand from the wrist, curled at the fingertips. Paint in rest-frame pixels.
R: local value; G: key and pigment scumble; B: skylit ridges. All channels premultiplied.
"""
import numpy as np
import cv2 as cv

SIZE=(896,768)
ORIGIN=(-192,480)
AA=3

def contour(coords):
    a=np.asarray(coords,float).reshape(-1,2)
    # First anchor followed by the two handles and end of each cubic.
    b=a[1:].reshape(-1,3,2)
    p=np.concatenate((a[:-1:3,None,:],b),axis=1)
    t=np.linspace(0.,1.,22)[:,None]
    mat=np.hstack(((1-t)**3,3*t*(1-t)**2,3*(1-t)*t**2,t**3))
    return np.rint((np.matmul(mat,p).reshape(-1,2)-ORIGIN)*AA).astype('i')

# The index and middle fingers are slightly foreshortened and overlap at the base.
outline=[
    -135,1230,
    -56,1134,125,956,193,860,
    194,853,196,848,202,845,
    205,839,204,832,211,826,
    225,801,200,781,224,712,
    232,685,229,671,250,639,
    262,624,261,604,267,592,
    274,577,290,578,298,595,
    308,612,302,634,294,651,
    287,665,288,680,289,687,
    292,695,310,697,329,688,
    352,677,364,662,382,653,
    391,647,396,638,408,630,
    429,617,432,604,446,591,
    451,586,457,584,463,575,
    474,561,491,555,499,565,
    510,579,489,600,482,608,
    478,613,467,630,468,636,
    477,626,485,618,494,609,
    506,599,517,588,527,584,
    541,578,557,571,563,585,
    571,603,544,614,530,635,
    528,639,527,642,526,645,
    533,641,541,637,551,631,
    567,622,579,621,583,633,
    589,646,571,658,561,667,
    553,675,543,688,535,693,
    526,699,518,706,508,714,
    515,712,526,707,536,709,
    552,714,546,731,534,740,
    526,746,509,762,497,769,
    476,781,464,797,438,809,
    394,840,346,861,316,871,
    307,874,308,883,298,887,
    293,899,286,895,279,907,
    235,977,173,1179,159,1230,
    61,1230,-53,1230,-135,1230,
]

def gesture():
    w,h=SIZE
    y,x=np.mgrid[0:h,0:w].astype('f')
    x+=ORIGIN[0];y+=ORIGIN[1]
    def poly(path,blur=0.):
        q=contour(path)
        buf=np.zeros((h*AA,w*AA),'uint8')
        cv.fillPoly(buf,[q],255,cv.LINE_AA)
        mask=cv.resize(buf,(w,h),interpolation=cv.INTER_AREA).astype('f')/255.
        return cv.GaussianBlur(mask,(0,0),blur) if blur else mask
    def wash(cx,cy,a,b,angle=0.):
        r=np.deg2rad(angle)
        u,v=x-cx,y-cy
        X,Y=np.cos(r)*u+np.sin(r)*v,np.cos(r)*v-np.sin(r)*u
        return np.exp(-(X/a)**2-(Y/b)**2).astype('f')
    alpha=poly(outline,.41)
    rng=np.random.default_rng(149)
    def grain(w0,h0):
        return cv.resize(rng.normal(size=(h0,w0)).astype('f'),SIZE,interpolation=cv.INTER_CUBIC)
    texture=.35*grain(281,359)+.24*grain(76,137)+.21*grain(21,42)+.20*grain(730,620)
    pigment=.19+.31*wash(351,753,163,79,-24)+.21*wash(241,756,61,107,12)
    key=.13+.32*wash(308,737,86,159,42)+.27*wash(246,741,49,100,24)
    rim=.07*wash(360,665,85,61)
    for px,py,l,w0,a,p in [(459,606,82,21,-48,.53),(496,633,100,23,-40,.5),
                      (510,680,88,19,-36,.42),(491,743,74,17,-35,.36),
                      (264,658,85,29,-70,.56),(134,951,219,77,-53,.25)]:
        tone=wash(px,py,l,w0,a)
        key+=p*tone
        pigment+=.58*p*tone
    def mark(hue,path,blur=.38):
        nonlocal pigment,key,rim
        m=poly(path,blur)
        pigment+=hue[0]*m
        key+=hue[1]*m
        rim+=hue[2]*m
    dark=(-.16,-.16,0)
    shade=(-.095,-.083,-.02)
    light=(.14,.16,.045)
    edge=(.13,.16,.46)
    gleam=(.16,.18,.11)
    # Turn the fingertips into the viewer. Each stretched seam belongs to a
    # particular knuckle; the glove has no outline floating over the scenery.
    mark(shade,[313,694,365,699,394,661,425,646,440,634,459,609,473,598,
        484,590,496,590,501,570,514,603,460,643,435,667,
        410,692,374,713,344,721,335,708,326,701,313,694])
    mark(dark,[350,705,386,684,396,693,447,647,451,642,458,638,470,626,
        463,637,452,650,437,660,404,686,395,705,350,705])
    mark(dark,[387,734,423,718,431,699,456,690,481,677,504,654,532,637,
        522,646,508,666,486,678,448,699,428,731,387,734])
    mark(dark,[423,770,453,746,467,751,503,720,492,737,455,754,423,770])
    mark(shade,[476,768,483,762,510,758,541,724,506,774,459,818,400,829,
        350,852,310,893,276,876,292,840,360,852,401,812,
        431,781,469,778,476,768])
    mark(light,[356,661,396,643,429,605,460,578,476,565,487,554,500,567,
        476,567,476,592,453,603,434,612,437,630,408,641,391,647,383,664,356,661])
    mark(light,[406,685,444,667,467,630,495,612,513,599,545,566,566,584,
        541,585,539,607,511,617,475,632,457,667,406,685])
    mark(light,[453,696,478,676,496,665,523,647,540,635,572,612,586,631,
        557,630,557,649,533,653,509,661,475,687,453,696])
    mark(light,[463,746,502,719,527,699,546,714,516,714,493,741,463,746])
    mark(edge,[428,611,458,565,488,547,500,567,476,554,458,593,428,611])
    mark(edge,[496,608,523,581,557,559,563,587,554,576,528,595,496,608])
    mark(edge,[534,640,548,630,577,612,584,634,571,619,551,639,534,640])
    # Short, tapered folds lie across a flexed joint, not along every digit.
    for path in (
        [406,632,418,629,434,634,439,646,430,636,418,633,406,632],
        [429,667,439,666,457,679,459,688,453,679,441,671,429,667],
        [468,687,481,683,488,704,490,706,483,692,476,689,468,687],
        [456,747,463,745,477,760,476,768,472,760,464,750,456,747],
        [459,583,468,584,481,592,482,602,477,594,472,590,459,583],
        [493,609,501,607,514,615,516,625,512,616,502,611,493,609]):
        mark((-.11,-.12,.015),path,.62)
    # Raised thumb and a soft thenar roll flowing through to the wrist.
    mark(shade,[285,690,309,716,331,722,343,766,307,708,283,692,252,685,
        263,681,273,682,285,690])
    mark(light,[213,809,222,740,256,737,279,738,248,716,232,735,229,747,
        225,710,271,671,295,707,336,753,303,795,267,799,253,801,236,797,213,809],5.)
    mark(light,[226,723,229,650,256,650,263,600,274,570,291,574,297,600,
        279,572,277,635,259,649,245,662,243,700,226,723])
    mark(edge,[244,648,264,620,257,569,287,581,267,580,269,627,244,648])
    mark(shade,[295,648,278,658,266,646,255,637,262,652,287,665,295,648])
    mark(shade,[300,695,344,702,362,684,391,745,360,692,338,715,300,695])
    mark(shade,[355,666,373,668,398,685,406,710,392,688,371,679,355,666])
    mark(shade,[399,784,382,763,339,766,325,768,360,770,377,770,399,784])
    mark(light,[254,803,276,769,300,765,328,770,389,785,420,773,459,755,
        437,789,392,811,351,811,320,811,288,789,254,803],2.2)
    mark(shade,[219,810,259,786,312,821,366,819,338,829,292,849,281,853,
        277,823,255,810,219,810],1.4)
    # The near cuff turns around the wrist, not across the thumb.
    mark(shade,[201,841,238,794,304,845,308,886,272,837,231,832,201,841],.95)
    mark(gleam,[202,843,203,822,257,801,282,849,254,821,219,823,202,843])
    mark(edge,[208,832,219,815,244,813,261,829,244,816,226,823,208,832])
    mark(light,[191,864,189,831,254,825,274,889,246,846,205,842,191,864])
    mark(shade,[184,875,219,835,249,855,276,906,245,865,214,854,184,875])
    mark(light,[166,897,177,879,215,846,239,871,226,864,201,866,166,897],1.1)
    mark(shade,[239,878,290,909,235,973,160,1196,131,1149,94,1115,78,1087,
        124,1015,228,944,239,878],4.2)
    mark(light,[-59,1114,88,991,172,858,194,865,183,881,191,883,154,929,
        110,980,30,1051,-59,1114],2.)
    # Soften the ink edge and catch broken reflected light on outward ridges.
    dist=cv.distanceTransform((alpha>.5).astype('uint8'),cv.DIST_L2,5)
    nx,ny=cv.spatialGradient(np.uint8(cv.GaussianBlur(alpha,(0,0),3.6)*255))
    top=np.clip(.56*nx/202.+ny/191.,0,1)
    rim+=np.exp(-(dist/3.9)**2)*(.72+.32*texture)*top
    pigment+=.035*texture-.082*np.exp(-dist**2*.65)
    key+=.055*texture
    # Finishing pose. The wrist turns towards the centre while the fingertip
    # anchors stay near the second hand and the bouquet. Only the distal ends curl.
    def smooth(a,b,p):
        t=np.clip((p-a)/(b-a),0.,1.)
        return t*t*(3.-2.*t)
    u,v=x.copy(),y.copy()
    for i in range(7):
        root=smooth(681.,985.,v)*(1.-smooth(279.,465.,u))
        thumb=(1.-smooth(284.,395.,u))*(1.-smooth(654.,804.,v))
        rise=smooth(355.,480.,u)
        fold=smooth(441.,555.,u)
        dx=89.*root+43.*thumb+8.*(1.-rise)-6.*fold
        finger=12.*np.exp(-((u-444.)/61.)**2)*rise-4.*fold
        dy=20.*root+3.*thumb+finger-(v-631.)*.083*rise
        u=x-dx
        v=y-dy
    dx=(u-ORIGIN[0]+.53*texture).astype('f')
    dy=(v-ORIGIN[1]+.46*grain(120,135)).astype('f')
    tex=np.clip(np.stack([pigment,key,rim],-1),0,1)
    out=np.dstack((tex*alpha[:,:,None],alpha)).astype('f')
    out=cv.remap(out,dx,dy,cv.INTER_LINEAR)
    return np.uint8(255.*cv.GaussianBlur(out,(0,0),.42)+.5)

