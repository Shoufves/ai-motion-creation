"""A prismatic cut through the back of the firmament.
A bank is specified by its birth and exit along the common spatial locus.
The far field has the longest wavelength. Near leaves run across that field.
"""
import numpy as np
from math import pi
from scipy.interpolate import PchipInterpolator
from reprise import frame,space,score,gc,polar

def sections(o,after):
    def rib(t0,t1,side,level,kind,bank,warp=.0):
        low,high=map(lambda f:float(space(score(f))),(t0,t1))
        s=np.linspace(low,high,int((high-low)/7)+3)[:,None]
        p,r,h,d=frame(s)
        phase=(s-low)/(high-low)
        v=np.linspace(-1.,1.,29)[None,:]
        a=bank(s)*pi/180.
        w=1.0+.16*np.sin(.0081*s+side*2.3)+.091*np.cos(.0237*s+2.8*side)
        bend=np.sin(.007*s+kind+side)
        q=np.sin(.0026*s+1.28*side+level*.67)
        closing=1.0-np.sin(phase*pi)**.28
        retreat=1.+15.*closing**2
        gap=(39.,115.,234.,527.)[level]*(1.31 if after else 1.)
        span=(177.,386.,634.,969.)[level]*(1.18 if after else 1.)
        span=span*(1.-.66*closing)
        x=side*gap*(w*retreat+.62*v*v+.21*bend*v)
        y=v*span+gap*(.58*q+.23*bend+.31*side)
        turn=a+warp+.42*v*q+.11*np.sin(phase*13.)-.19*v*v
        x,y=polar(x,y,turn)
        z=span*(.22*v*side+.12*v*v*bend+.052*np.sin(v*6.5+phase*26.)+.024*np.cos(v*15.+phase*34.))
        q=p+x[...,None]*r+h*y[...,None]+d*z[...,None]
        o.mesh(q,266,(side,level,kind),gc(s,v))
    if not after:
        keys=np.array([(8518,-17),(8558,-41),(8580,-11),(8614,28),(8642,69),
                       (8667,111),(8699,125),(8724,188),(8762,222),(8804,249),(8833,263)])
        bank=PchipInterpolator(space(score(keys[:,0])),keys[:,1])
        for row in [(8532,8630,-1,0,0,.06),(8559,8677,1,0,1,-.53),
                    (8627,8736,-1,0,2,.52),(8693,8809,1,0,3,-.42),
                    (8730,8821,-1,0,4,.27),
                    (8518,8699,-1,1,5,.63),(8537,8674,1,1,6,-.09),
                    (8652,8823,1,1,7,.6),(8687,8820,-1,1,8,-.92),
                    (8533,8820,-1,2,9,-1.14),(8552,8814,1,2,10,1.43)]:
            rib(*row[:5],bank,row[5])
    else:
        keys=np.array([(8874,51),(8901,42),(8936,-31),(8969,-59),(8999,-53),(9029,7),(9058,68),
                       (9088,93),(9119,75),(9142,54),(9183,153),(9222,140),(9300,81),(9334,22)])
        bank=PchipInterpolator(space(score(keys[:,0])),keys[:,1])
        for row in [(8887,8973,1,0,11,.82),(8906,8960,-1,0,12,-.46),
                    (8982,9063,-1,0,13,.37),(9032,9108,1,0,14,-.1),
                    (8882,8993,-1,1,15,.11),(8947,9079,1,1,16,.72),
                    (8985,9111,-1,1,17,-.9),(8882,9104,-1,2,18,1.23),
                    (8902,9093,1,2,19,1.86),(9161,9276,-1,1,20,.15),
                    (9181,9270,1,1,21,.62),(9197,9314,1,2,22,1.6)]:
            rib(*row[:5],bank,row[5])
