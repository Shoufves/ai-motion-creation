"""Local cels for 天折. All cut paths are in original artwork pixels, origin top left."""
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'PV/runtime'))
import cv2 as cv
ART = Path('production/06/Reverse/Art')
SOURCE = ROOT/'generated_images/image-2026-12-19_10-31-44.png'
H,W=1728,1152

def path(start,*commands):
    # Cubic strokes sampled in artwork space and scan-converted at 1/16 px.
    u=np.linspace(0.,1.,60)[:,None]
    v=1-u
    points=[np.array(start,dtype=float)]
    for cmd in commands:
        if len(cmd)==2:points.append(np.array(cmd))
        else:
            a,b,c=np.reshape(cmd,(3,2))
            points.extend(v**3*points[-1]+3*u*v*v*a+3*u*u*v*b+u**3*c)
    return np.int32(np.round(np.array(points)*16))

def mask(*parts):
    image=np.zeros((H,W),np.uint8)
    cv.fillPoly(image,[path(*parts)],255,cv.LINE_AA,shift=4)
    return image

def dab(layer,c,*parts):
    cv.fillPoly(layer,[path(*parts)],tuple(bytes.fromhex(c))+(255,),cv.LINE_AA,shift=4)

def cell(name,img):
    target=ART/(name+'.png')
    if name in ('Body','Skirt','Sleeve','Boots'):
        _,ids,stats,_=cv.connectedComponentsWithStats(np.uint8(img[:,:,3]>55))
        solid=(stats[ids,cv.CC_STAT_AREA]>650)&(ids>0)
        img[:,:,3][cv.dilate(np.uint8(solid),np.ones((3,3),np.uint8))==0]=0
        if name=='Skirt':
            pocket=mask((610,586),(703,584),(769,819),(765,982),
                        (655,955),(426,910),(560,661))
            holes=(pocket>20)&(img[:,:,3]<198)
            img[holes]=[78,47,83,255]
    out=cv.cvtColor(img,cv.COLOR_RGBA2BGRA)
    cv.imencode('.png',out,[cv.IMWRITE_PNG_COMPRESSION,4])[1].tofile(target)

def gated(img,m):
    p=img.copy()
    p[:,:,3]=np.minimum(p[:,:,3],m)
    return p

def key():
    a=cv.cvtColor(cv.imdecode(np.fromfile(SOURCE,np.uint8),1),cv.COLOR_BGR2RGB).astype('f')
    r,g,b=cv.split(a)
    coverage=np.clip(1.-np.maximum(g-b-2.,0)/248.,0,1)
    coverage=np.where(((g>236)&(b<18))|(coverage<.12),0.,coverage)
    rgb=np.clip((a-(1.-coverage[:,:,None])*np.float32([151,253,1]))/
                np.maximum(.06,coverage[:,:,None]),0,255)
    rgb[:,:,1]=np.minimum(rgb[:,:,1],np.maximum(rgb[:,:,0],rgb[:,:,2])+2.)
    return np.uint8(np.dstack([rgb,255.*coverage])+.5)

def prepare():
    ART.mkdir(parents=True,exist_ok=True)
    a=key()
    # The new, higher back line follows the scapula, under the two shoulder straps.
    bodice=a.copy()
    dab(bodice,'1c2943',(499,368),(567,360),(622,381,666,356,677,350),
        (697,359),(713,422),(695,502),(576,500))
    dab(bodice,'374461',(528,361),(598,364),(638,383,667,360,678,351),
        (676,360),(632,384,594,394,582,432),(570,389))
    dab(bodice,'24334d',(636,373),(650,369,673,357,678,352),(679,442),(653,410))
    dab(bodice,'111c38',(582,472),(642,478,677,450,705,405),(706,490),(640,507),(586,492))
    dab(bodice,'39506c',(682,354),(685,352),(694,411,692,432,690,454))
    dab(bodice,'263450',(580,446),(601,503,619,524,673,535),(627,532),(596,520))
    dab(bodice,'0c1832',(591,550),(636,534,676,546,706,531),(706,541),(648,539))
    dab(bodice,'1a243e',(546,314),(556,309),(566,365),(557,364))
    # Reconstruct the occluded shoulder, rather than moving a cut-out of the arm with the hair.
    skin=np.zeros_like(a)
    dab(skin,'e6d5d4',(574,197),(643,212),(664,292),(607,340),(550,339))
    dab(skin,'e9d8d0',(607,255),(598,297,525,271,514,307),
        (508,324,515,354,512,393),(556,393),(564,356),(583,360,626,387,653,363),
        (638,294))
    dab(skin,'9e96b0',(552,315),(554,329,558,352,569,360),(552,367))
    dab(skin,'b4a4b6',(550,315),(525,342,528,370,519,381),(544,394))
    dab(skin,'9d95ae',(572,275),(582,293,596,312,616,337),(585,314))
    dab(skin,'20304f',(513,377),(523,373,546,373,564,389),
        (550,451,543,505,529,558),(493,567))
    dab(skin,'101e36',(552,385),(555,389),(547,483),(529,514))
    dab(skin,'141f38',(545,288),(554,285),(556,364),(547,359))
    hair=mask((80,24),(716,24),(681,122),(666,168),
        (664,141,645,136,646,171),(650,204,634,311,602,365),
        (582,403,574,425,550,471),(538,499,517,521,496,541),
        (482,560,445,582,396,611),(357,690),(68,690))
    ca=gated(a,hair)
    # Split the outer blade and the last two ribbon tips at their natural fork.
    wing=mask((90,90),(458,90),(475,265),(444,318,276,332,246,420),
              (175,452),(20,450),(20,90))
    ca[365:,:,3][ca[365:,:,2]<113]=0
    wisp=np.zeros_like(a)
    dab(wisp,'a1adcf',(571,182),(484,277,448,330,334,368),
        (224,408,186,438,168,514),(156,431,239,380,323,353),
        (440,314,492,271,571,182))
    dab(wisp,'fffdf6',(554,202),(483,287,401,346,300,369),
        (221,391,170,450,168,514),(159,425,234,372,308,356),
        (409,332,482,281,554,202))
    dab(wisp,'edecff',(491,274),(413,367,146,349,154,498),
        (134,345,409,362,491,274))
    dab(wisp,'f7f7ff',(547,194),(447,350,375,296,208,418),
        (258,333,460,332,535,174))
    ca[:,:,3]=np.minimum(ca[:,:,3],255-cv.erode(wing,np.ones((3,3),np.uint8)))
    dab(ca,'a2abd0',(507,189),(476,270,415,298,328,355),
        (418,321,495,257,507,189))
    dab(ca,'faf8fb',(529,126),(463,236,503,259,377,320),(437,310,500,239,501,205))
    # Parts visible behind the cap.
    base=gated(bodice,mask((658,143),(719,138),(819,307),(816,578),
        (698,578),(581,572),(581,616),(468,821),(401,803),(503,511),
        (570,430),(602,361),(640,323,645,213,644,164)))
    base[:,:,3]=np.minimum(base[:,:,3],255-cv.erode(hair,np.ones((4,4),np.uint8)))
    base[:,:,3]=np.minimum(base[:,:,3],mask((347,96),(930,97),(939,530),(717,556),
        (615,542,593,568,574,571),(566,604),(495,732),(453,792),(421,787)))
    c=base[:,:,3:]/255.
    base=np.uint8(np.concatenate([c*base[:,:,:3]+(1-c)*skin[:,:,:3],
                       np.maximum(base[:,:,3:],skin[:,:,3:])],axis=2))
    # Fill in the side panel revealed by the lifted lock.
    dab(base,'1b293f',(555,358),(584,361),(607,371,614,377,626,376),
        (620,474),(603,512),(571,496),(551,461))
    dab(base,'1e2c45',(566,348),(585,364),(620,370,625,375,655,364),
        (620,444),(579,465))
    dab(base,'111d34',(556,363),(562,410,563,445,583,489),(553,467))
    arm=mask((695,337),(700,353,701,378,703,421),
        (699,456,705,508,718,559),(742,631,778,697,781,761),
        (783,837),(790,915),(868,924),(853,357),(800,217),(750,254),(704,287))
    right=gated(a,arm)
    right[560:,:,3][right[560:,:,0]>72]=0
    skirt=gated(a,mask((579,569),(603,559,662,541,719,556),
                     (730,589,767,672,780,748),(805,997),(848,1096),
                     (687,1075),(679,975),(572,948),(584,965),(518,941),(520,1074),
                     (251,1086),(234,786),(405,855),(463,781,515,718,575,604)))
    # Separately painted hem behind the near glove and knees.
    dab(skirt,'835480',(733,658),(779,736),(789,848),(797,1032),(752,1017))
    dab(skirt,'bb7892',(741,705),(774,712,789,900,795,1027),
        (756,1012),(759,937,755,850,741,705))
    dab(skirt,'43315c',(721,724),(739,830,724,904,716,992),(726,994))
    skirt[590:,:,3][skirt[590:,:,0]<75]=0
    skirt[1020:,495:741,3]=0
    dab(skirt,'7d5077',(368,890),(405,817,467,787,503,728),(457,819),(429,858))
    dab(skirt,'bb7892',(314,920),(371,850,415,816,470,776),(417,838),(348,909))
    lining=np.zeros_like(a)
    dab(lining,'523562',(368,960),(432,847),(592,828),(742,951),(776,1031),
        (704,1056,512,1071,369,1009))
    dab(lining,'38294d',(447,950),(587,871),(703,951),(732,1032),
        (666,1043,537,1056,444,1030))
    # The boots swing independently in front of the back hem.
    legs=gated(a,mask((516,952),(709,1000),(740,1014),(776,1667),(431,1666),(467,1150),(521,1073)))
    legs[:,:,3]=np.minimum(legs[:,:,3],mask((510,941),(612,969),(750,1004),
            (762,1659),(673,1661),(543,1660),(503,1646),(475,1514),(471,1185),(523,1058)))
    legs[895:1068,:,3][legs[895:1068,:,0]>70]=0
    dab(legs,'172a42',(510,887),(637,892),(607,1032),(533,1065))
    dab(legs,'1d304c',(651,925),(746,947),(721,1052),(650,1080))
    base[578:,:,3][base[578:,:,0]>88]=0
    dab(base,'1d2d49',(487,611),(527,599),(509,706),(473,756),(475,695))
    dab(base,'1d2d49',(464,775),(503,710),(501,808),(471,834))
    dab(base,'212c48',(580,540),(715,519),(728,612),(583,615))
    dab(base,'0e182f',(581,559),(622,530,674,542,710,526),(721,594),(590,610))
    keep=mask((382,20),(900,20),(903,365),(714,400),(716,440,706,488,703,517),
              (715,581),(715,641),(552,648),(547,897),(464,860),(407,716))
    base=gated(base,keep)
    right=gated(right,mask((676,263),(779,260),(765,375),
        (753,423,754,448,759,487),(761,542,791,565,794,663),
        (802,723,817,789,825,815),(833,924),(724,915),(674,480)))
    # A new far forearm and strap, connecting beneath the changing hair overlap.
    dab(base,'162646',(512,381),(520,374,546,376,556,383),
        (547,441,543,538,532,582),(526,616,491,744,484,794),(459,800),
        (477,675,468,632,494,562),(500,513,506,444,512,381))
    dab(base,'283754',(508,426),(491,535),(490,590),(503,546))
    dab(base,'171f3a',(548,354),(580,370,607,375,632,377),
        (605,403),(550,419))
    dab(base,'252c48',(545,289),(553,290),(557,365),(550,368))
    dab(base,'1d2541',(549,358),(567,364),(583,389),(549,392))
    dab(base,'ead9d7',(561,338),(582,346),(619,374),
        (607,373,583,368,561,361))
    skirt=gated(skirt,mask((200,516),(705,519),(717,556),(724,588),
        (797,825),(849,1099),(171,1099)))
    # Behind the luminous locks a separate darker plume and a sunlit thread.
    under=np.zeros_like(a)
    dab(under,'8497c0',(593,149),(556,297,454,324,432,358),
        (347,470,183,444,167,604),(166,490,270,442,332,409),(494,313,456,207,593,149))
    dab(under,'bbcbe5',(497,250),(453,381,194,401,149,526),
        (194,363,354,409,497,250))
    dab(under,'fbfbff',(498,252),(444,332,192,401,157,508),
        (199,376,380,372,498,252))
    dab(under,'a9bae0',(584,216),(575,438,393,553,457,656),
        (384,590,503,458,510,412),(441,524,365,532,387,615),
        (339,531,537,397,584,216))
    dab(under,'eff6ff',(559,358),(500,519,398,552,457,657),
        (406,581,520,433,559,358))
    dab(under,'b2bee0',(574,239),(541,379,504,467,471,517),
        (492,390,500,330,574,239))
    fine=np.zeros_like(a)
    dab(fine,'edf1ff',(538,205),(481,351,237,283,146,446),
        (220,284,481,350,538,205))
    dab(fine,'fefdf8',(557,205),(504,430,164,397,221,594),
        (158,418,491,406,557,205))
    dab(fine,'fffef3',(610,239),(613,482,352,609,413,661),
        (341,627,615,439,610,239))
    for name,img in [('Sleeve',right),('Body',base),('Crown',ca),('Feather',wisp),
                     ('Linings',under),('Filaments',fine),('Skirt',skirt),('Boots',legs),
                     ('Hem',lining)]:
        cell(name,img)

if __name__=='__main__':
    prepare()
