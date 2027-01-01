import numpy as np
from math import pi,cos,sin
from scipy.interpolate import PchipInterpolator
def path(rows):
    v=np.asarray(rows,float)
    return PchipInterpolator(v[:,0],v[:,1:],axis=0)
def e(a,b,f):
    t=np.clip((f-a)/(b-a),0.,1.)
    return t*t*(3.-2.*t)

# Boat space +Z = outbound = -X of the original berth. Gravity is -Y.
# The projected hub is tied to the nozzle, not the midpoint of the frame.
def course(f):
    if f<3994:
        from launch import passage
        return passage(f)
    t=f-3994
    return 1.24*t+.0031*t*t+.003*max(0.,f-4119)**2-.0057*max(0.,f-4268)**2
def hull(f,live=True):
    if live and f<3994:
        from launch import depart
        return depart(f)
    t=f-3994
    x=1.97*sin(.035*t)-.75*sin(.062*t+.04)
    y=2.584+.185*cos(.077*t)+.24*sin(.028*t)+.18*e(4069,4095,f)
    bank=.36*sin(t*.057-.3)-.387*sin(t*.026+.57)+.664*(e(4175,4205,f)-e(4205,4240,f))
    pitch=.025*sin(.063*t)+.06*(e(4033,4048,f)-e(4054,4072,f))+.055*(e(4121,4139,f)-e(4139,4159,f))
    c,s=cos(bank),sin(bank)
    a,b=cos(pitch),sin(pitch)
    rot=np.array([[c,-s,0],[s,c,0],[0,0,1]])@np.array([[1,0,0],[0,a,b],[0,-b,a]])
    return np.array([x,y,0.]),rot

# azimuth, distance, height of lens, aim up, roll, equivalent focal px (1600 wide), image register.
bankA=path([
 [3994,1.065,11.,6.65,-.17,.32,1025,810,409],
 [4004,1.423,9.75,4.17,.1,.19,1060,801,407],
 [4012,1.69,9.14,2.81,.036,-.08,1111,765,446],
 [4025,1.17,10.6,1.465,.195,-.22,1097,682,462],
 [4036,.97,8.7,2.721,.214,-.016,1117,673,417],
 [4042,1.236,7.19,4.251,.01,.226,1169,702,451],
 [4049,1.447,5.21,4.208,.31,.173,1124,959,561],
 [4055,1.556,6.584,3.04,.21,-.02,1012,1068,554],
 [4064,1.56,7.877,2.69,.236,-.087,947,1074,539],
 [4069,1.504,9.,2.593,.208,-.1,873,994,539]])
bankB=path([
 [4069,1.325,6.99,9.7,.23,-.257,912,954,490],
 [4076,.943,9.5,11.1,.41,-.511,996,777,422],
 [4086,.746,12.43,10.344,.13,-.479,1021,811,527],
 [4098,.593,14.771,7.268,.011,-.295,1035,934,551],
 [4108,.305,15.213,3.951,-.028,.084,944,993,540],
 [4118,.123,13.764,1.66,-.14,.216,933,937,463],
 [4131,.423,9.62,1.14,.27,.247,910,798,424],
 [4135,.463,7.177,1.943,.37,.212,992,765,441],
 [4139,.266,7.59,3.891,.371,.161,858,708,461]])
bankC=path([
 [4139,.266,7.59,3.891,.371,.161,858,708,461],
 [4143,.168,9.43,4.75,.314,.118,779,695,474],
 [4148,.271,11.7,3.986,.35,.256,801,772,529],
 [4165,.49,15.765,2.167,.14,.324,872,902,489],
 [4184,.17,17.81,1.548,.327,-.213,984,853,466],
 [4192,-.108,16.676,2.41,.256,-.375,921,756,500],
 [4209,-.39,13.611,6.347,.03,-.526,896,691,565],
 [4221,-.485,12.02,7.604,.14,-.321,892,675,533],
 [4236,-.261,13.121,4.697,.274,.131,830,749,463],
 [4247,.153,16.68,2.95,.19,.176,799,920,465],
 [4256,.412,13.41,2.002,.196,.027,822,892,451],
 [4267,.293,10.343,1.726,.19,-.137,862,771,457],
 [4275,.168,8.447,2.48,.175,-.062,867,797,427],
 [4283,.086,6.19,2.67,.16,0.,945,778,473]])
bankD=path([
 [4283,1.532,35.41,3.81,.08,-.063,914,711,429],
 [4294,1.62,51.13,3.433,.08,-.046,947,633,412],
 [4312,1.703,60.368,3.02,.08,-.029,983,576,394],
 [4320,1.73,62.95,2.98,.08,-.022,989,509,393]])
# The lens overtakes underneath the port lip, then the carrier catches up
# on the starboard side. No look-at singularity as it leaves the frame.
over=path([
 [4155,-5.8,3.,-11.5,.37,.04,.28,821,800,466],
 [4162,-6.1,2.68,-10.41,.351,.085,.298,826,766,481],
 [4170,-3.74,1.62,-4.855,.17,.094,.095,816,732,527],
 [4176,-1.665,.943,.547,.036,.098,-.135,777,766,484],
 [4186,-.849,1.124,7.038,-.076,.115,-.36,711,769,472],
 [4193,.515,2.443,10.176,-.057,.036,-.403,721,758,459],
 [4200,2.753,4.711,6.378,-.018,-.113,-.274,711,788,492],
 [4208,4.115,5.139,.312,-.037,-.145,-.01,721,823,482],
 [4215,4.176,5.646,-6.26,-.267,-.31,.29,827,892,477],
 [4223,5.436,7.284,-10.14,-.481,-.412,.451,841,824,423],
 [4231,5.11,5.878,-11.72,-.396,-.221,.354,875,794,417],
 [4239,3.025,4.181,-11.829,-.176,-.109,.17,851,760,454]
])
def angles(h,t,roll):
    fw=np.array([sin(h)*cos(t),sin(t),cos(h)*cos(t)])
    right=np.array([cos(h),0.,-sin(h)])
    down=np.cross(right,fw)
    return np.array([right*cos(roll)+down*sin(roll),down*cos(roll)-right*sin(roll),fw])
def camera(f,live=True):
    if live and f<3994:
        from launch import view
        return view(f)
    curves=bankA if f<4069 else bankB if f<4139 else bankC if f<4283 else bankD
    h,r,y,k,roll,focal,u,v=curves(f)
    pos,pose=hull(f,live)
    org=pos-r*np.array([sin(h),0,cos(h)])
    org[1]=y
    fw=pos+np.array([0.,k,0.])-org
    fw/=np.linalg.norm(fw)
    right=np.array([cos(h),0,-sin(h)])
    down=np.cross(right,fw)
    rot=np.array([right*cos(roll)+down*sin(roll),down*cos(roll)-right*sin(roll),fw])
    if 4155.<f<4239.:
        x,y,z,az,pit,bank,F,U,V=over(f)
        weight=e(4155,4167,f)*(1.-e(4225,4239,f))
        org=(1.-weight)*org+weight*np.array([x+pos[0],y,z])
        tilt=np.arcsin(fw[1])
        h=weight*az+(1.-weight)*h
        rot=angles(h,weight*pit+(1.-weight)*tilt,weight*bank+(1.-weight)*roll)
        u,v,focal=(1.-weight)*np.array([u,v,focal])+weight*np.array([U,V,F])
    return org,rot,np.array([u,v,focal]),pos,pose
