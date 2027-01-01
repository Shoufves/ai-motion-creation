"""Construct branched, solid frost. Coordinates are in the original hoar chart."""
from math import cos, sin
from random import Random

import numpy as np


# Offset across the stem, depth, illumination family. The tiny sloped table
# next to the edge is a real facet: the bright rim cannot detach in perspective.
RIM = (
    (-1.00, .055), (-.89, -.32), (-.28, -.79), (-.145, -.86),
    (-.015, -.89), (.83, -.37), (1., -.08), (.76, .49), (.08, .75), (-.74, .46)
)


def forest(seed, slope=False, close=False):
    rng = Random(seed)
    u = rng.uniform
    vertices, indices, joints = [], [], []
    count = 0

    accents=Random(seed+2427)

    def shoot(start, vector, radius, rank, parent=0., variant=0, basal=False):
        nonlocal count
        count += 1
        length = np.linalg.norm(vector)
        axis = vector / length
        right = np.array([-axis[1],axis[0],0.])
        right /= np.linalg.norm(right)
        front = np.cross(axis, right)
        tone = u(0,1)
        bevel = u(.62, .84)
        lean = u(-.29, .27)
        # A narrow root grows into a broad junction, then a long bevel
        # turns into a bevelled spear. No disconnected companion needles.
        if rank == 0:
            scale = [(-.74,1.9),(-.18,1.56),(-.06,1.2),(.035,1.25),(.18,1.04),(.44,.88),
                     (.66,.68),(.79,.59),(.90,.33),(.967,.128),(1.,0.)]
            if not slope:
                scale = [(-11.,4.3),(-1.4,1.8)]+scale
        elif rank == 1:
            flare = max(.075, min(.23, parent/length*1.65))
            scale = [(0.,.63),(flare*.74,1.05),(flare,1.0),(.35,.88),
                     (bevel,.57),(.91,.185),(1.,0.)]
        else:
            scale = [(0.,.72),(.29,1.),(bevel,.72),(1.,0.)]

        children = []
        if rank < 2 and not basal:
            if rank == 0:
                anchors = (.125,.191,.319,.49,.585,.708,.814) if not variant else (.113,.258,.386,.54,.615,.777)
            else:
                anchors = (.265,.51,.68) if length>.168 else (.401,.62)
            for j,anchor in enumerate(anchors):
                for side in (-1,1):
                    if rng.random() < (.18 if rank==0 else .32):
                        continue
                    t = anchor + u(-.031,.031)
                    width = np.interp(t,*zip(*scale))*radius
                    if rank == 0:
                        size = (.24+.147*sin(4.8*t))*(1.-.68*t)*u(.74,1.18)
                        angle = u(.72,1.14)
                        if j in (1,4) and side==(-1 if variant else 1):
                            size *= .57
                            angle -= .23
                    else:
                        size = length*u(.20,.41)*(1.-.52*t)
                        angle = u(.66,1.24)
                    depth = u(-.29,.31)
                    arm = axis*cos(angle)+right*(side*sin(angle))+front*depth
                    thick = min(width*.68,size*u(.036,.070) if rank==0 else size*u(.061,.133))
                    if thick < .0019 or size<width*2.3:
                        continue
                    children.append((t,arm*size,thick,width))
                    if rank==0 and rng.random()<.34:
                        sprout = arm - axis*.34 + front*u(-.4,.4)
                        children.append((t+.009,sprout*size*.44,thick*.49,width))
        # Stagger the foot and its few smaller twinned crystals about a
        # common growth point. The side crystals are not translated copies.
        r=accents.uniform
        if slope and rank==0:
            for j in range(7):
                side=(-1)**j
                t=-.46+j*.035
                arm=np.array([side*r(.042,.112),-r(.34,.53),r(-.066,-.024)])
                children.append((t,arm,r(.012,.022),radius*1.18))
        if rank==1 and length>.16 and not slope:
            for j in range(2+(seed<.54)):
                t=r(.016,.118)
                other=r(-.53,.52)
                arm=(axis+right*other+front*r(-.58,-.12))*length*r(.28,.67)
                children.append((t,arm,min(.58*radius,.058*np.linalg.norm(arm)),radius))
        if rank==0 and not slope:
            for j in range(6):
                t=.038+j*.133+r(.0,.04)
                arm=(axis+right*((-1)**j)*r(.17,.42)+front*r(-.33,-.12))*r(.114,.245)
                children.append((t,arm,r(.004,.009),radius))
        # All attachment points are explicit rings of the parent solid. A child
        # starts on the spinal axis, well behind the surface of its parent.
        rings=set([k for k,_ in scale]+[t for t,*_ in children])
        if rank<2:
            for t,arm,thick,_ in children:
                for dx in (-1.2,.87,2.3):
                    t1=t+thick/length*dx
                    if scale[0][0]<t1<.92:rings.add(t1)
        spans = sorted(rings)
        widths = np.interp(spans,*zip(*scale))*radius
        stations = {}
        first = len(vertices)
        for j,(t,w) in enumerate(zip(spans,widths)):
            centre = start + vector*t
            stations[t] = centre,w
            near = [(float(arm@right),max(0.,1.-abs(t-a-.5*wid/length)*length/(2.15*wid)))
                    for a,arm,wid,_ in children if abs(t-a)*length<3.*wid]
            for k,(x,z) in enumerate(RIM):
                skew = (.07*min(1.,.83-t) if t<.83 else 0.) * sin(4.*t+tone)
                offset = right*(x+z*lean+skew)+front*z
                join=max((factor for direction,factor in near if direction*x>0),default=0.)*abs(x)**.56
                p = centre + w*(1.+.117*join)*offset
                if slope:
                    p[0]=centre[0]+(p[0]-centre[0])*(.57 if rank==0 else .76)
                    p[1]=centre[1]+(p[1]-centre[1])*(1.32 if rank==0 else 1.83)
                vertices.append((*p, t,x,z,tone, rank,join,length,float(variant)))
            if not j:
                continue
            for k in range(len(RIM)):
                i = first+(j-1)*len(RIM)+k
                m = first+(j-1)*len(RIM)+(k+1)%len(RIM)
                indices.extend((i,m,i+len(RIM)))
                if w>0:indices.extend((m,m+len(RIM),i+len(RIM)))
        for k in range(1,len(RIM)-1):
            indices.extend((first,first+k+1,first+k))
        for t,arm,thick,width in children:
            origin,w = stations[t]
            joints.append((rank+1, w, thick))
            shoot(origin,arm,thick,rank+1,width,variant,slope and t<0)

    base = np.array([.465,.964,0.])
    vector = np.array([.043,-.92,0.])
    shoot(base,vector,.028 if not close else .0265,0,variant=seed%2)
    assert all(w>0 and child<w for _,w,child in joints)
    return np.asarray(vertices,'f4'),np.asarray(indices,'u4'),count
