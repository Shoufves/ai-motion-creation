"""The hypodermis, split chart and spiral share the world-space B2 camera."""
from puncture import *

def sheet(u,v,a,b,z,tilt,key):
    t=np.cos(tilt);s=np.sin(tilt)
    path=route(z)
    x=path[:,:,0]+a*t-b*s
    y=path[:,:,1]+a*s+b*t
    return np.dstack((x,y,z,u,v,np.full_like(u,float(key))))

def landfall():
    # The negative space is a single real lacuna in Vane, not a hole drawn over it.
    u,v=np.mgrid[0.:1.:271j,0.:1.:157j]
    a,b=(u-.379)*67.,(v-.356)*37.7
    z=52.6+.92*a+.41*b+3.5*np.sin(.22*a+.14*b)+.014*a*a
    yield sheet(u,v,a,b,z,.26+.024*a,20)
    # The departing far edge is caught on a broken fillet of the original coloured proof.
    u,v=np.mgrid[0.:1.:224j,0.:1.:93j]
    a=(u-.45)*80.
    b=-6.85-.005*a*a-v*(6.+6.*np.sin(u*3.))+.14*a+2.4*np.sin(.22*a+v)
    z=69.8-.51*a-10.*v+9.*np.sin(8.*u)
    yield sheet(u,v,a,b,z,-.71+.009*a,21)
    # From the recto of the sea chart to the shaded plateau on its verso.
    u,v=np.mgrid[0.:1.:311j,0.:1.:183j]
    a=(u-.54)*118.
    rim=4.6+3.75*np.sin(.147*a+.46)+.011*a*a+1.02*np.cos(.425*a)
    z=85.-.254*a+v*50.+2.7*np.sin(a*.129+v*6.4)
    b=rim+30.*v*v-3.33*np.sin(v*7.+a*.03)
    yield sheet(u,v,a,b,z,-.61+.739*v,22)
    # A coast viewed from beneath. Its actual land/water silhouette carries the occlusion.
    u,v=np.mgrid[0.:1.:272j,0.:1.:164j]
    a=(u-.51)*96.
    z=116.+.89*a+5.6*np.cos(a*.17)+5.*np.sin(9.*v)+.004*a*a
    b=(v-.65)*54.-7.9-.004*a*a
    yield sheet(u,v,a,b,z,.27-.011*a,23)
    # One fossil section internally laminated along a logarithmic spiral.
    u,v=np.mgrid[0.:1.:267j,0.:1.:136j]
    a=(u-.532)*74.
    b=(v-.365)*41.625+.007*a*a
    z=170.-.62*a-.01*a*a+.11*b+3.4*np.sin(.168*a+.108*b)
    yield sheet(u,v,a,b,z,-.02+.016*a,24)
    u,v=np.mgrid[0.:1.:382j,0.:1.:78j]
    h=.15+u*7.0
    r=(5.5+.22*np.exp(4.68*u))*(1.+v*1.52)
    z=127.+78.*u+4.2*v+2.*np.sin(h*1.61)
    a,b=r*np.cos(h),r*np.sin(h)
    yield sheet(u,v,a,b,z,-2.56,25)
