"""Hand-inked backfall between the nape and the wind-scattered outer locks."""
from nacre import OUT, Image, np, cv

def cell():
    a=np.zeros((2160,3840,4),np.uint8)
    t=np.linspace(0,1,160)[:,None]
    b=np.hstack(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3))
    def paint(rgb,*knots):
        p=np.float32(knots).reshape((-1,2))
        assert len(p)%3==1
        stroke=np.vstack([b@p[i:i+4] for i in range(0,len(p)-1,3)])
        cv.fillPoly(a,[np.int32(stroke*2+.5)],(*rgb,255),cv.LINE_AA)
    blue=(147,163,210)
    iris=(180,196,232)
    milk=(215,221,249)
    white=(239,245,255)
    paint(blue,889,472, 757,617, 936,691, 882,849,
                        926,799, 940,780, 928,712, 974,756, 1003,800, 958,885,
                        1111,765, 1064,623, 999,524, 951,478, 944,473, 889,472)
    paint(iris,896,487, 795,644, 973,758, 846,904,
                        951,839, 964,744, 913,640, 984,709, 1035,771, 985,835,
                        1140,715, 943,643, 896,487)
    paint(milk,868,539, 859,659, 1013,728, 974,862,
                         1067,731, 932,679, 868,539)
    paint(milk,860,553, 796,704, 959,769, 846,904,
                         981,795, 832,669, 860,553)
    paint(white,876,574, 891,687, 999,730, 974,862,
                          1037,735, 913,701, 876,574)
    paint(white,868,481, 742,641, 893,682, 838,795,
                          913,688, 782,649, 868,481)
    paint(iris,948,506, 1084,670, 1152,726, 1033,824,
                         1135,700, 1063,696, 948,506)
    paint(white,832,586, 799,671, 919,801, 829,861,
                          912,801, 792,676, 832,586)
    path=OUT/'Underlock.png'
    Image.fromarray(a).save(path,compress_level=1)
    return path
