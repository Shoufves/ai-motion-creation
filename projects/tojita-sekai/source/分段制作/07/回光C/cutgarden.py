"""Lift specific sprigs off the painted ground. Write straight-alpha leaves and
the repaired material underneath, not copies of the original background."""
from site07 import *

def save(name,pic):
    out=ART/(name+'.png')
    if not out.exists():Image.fromarray(pic).save(out,compress_level=2)
    else:assert np.array_equal(rgb(out),pic[:,:,:3]),name

def bed():
    src=rgb(ART/'Watch_House.png')
    a=src.copy()
    specs=[
    ('Sleeve',[(472,385),(502,378),(532,407),(549,411),(560,456),(534,482),(519,488),(473,470),(462,453),(473,442),(493,448)]),
    ('Bouton',[(967,493),(996,444),(1001,408),(1038,393),(1064,405),(1062,430),(1109,459),(1114,499),(1088,533),(1058,535),(1021,514),(963,510)]),
    ('Wallflower',[(361,862),(411,764),(446,765),(451,782),(471,758),(506,747),(499,781),(511,811),(496,835),(461,842),(443,863)]),
    ('Balcony',[(1214,510),(1321,450),(1362,467),(1358,533),(1431,576),(1400,669),(1310,703),(1203,695),(1203,634),(1175,624),(1185,561),(1194,524)])]
    for name,shape in specs:
        b=np.zeros(src.shape[:2],np.uint8)
        cv.fillPoly(b,[np.array(shape,np.int32)],255)
        r,g,bl=src.astype(np.int16).transpose(2,0,1)
        leaf=(g>bl+3)&(g>r-19)
        flower=(r>g+12)&(r>bl-14)&(g>114)
        if name=='Bouton':flower|=(r>166)&(g>167)&(r>bl-5)
        q=leaf if name=='Balcony' else (flower|leaf)
        mask=cv.morphologyEx((b*q).astype('uint8'),cv.MORPH_CLOSE,np.ones((3,3),np.uint8))
        mask=cv.GaussianBlur(mask,(3,3),.62)
        x,y,w,h=cv.boundingRect(np.array(shape,dtype='i'))
        cut=np.dstack((src,mask))[y:y+h,x:x+w]
        save(name,cut)
        print(name,(x,y,x+w,y+h),((mask>60).sum()))
        a=cv.inpaint(a,cv.dilate(mask,np.ones((3,3),np.uint8)),5,cv.INPAINT_TELEA)
    save('GardenClean',a)

    # Leftmost primroses in the gun emplacement become windward foreground.
    src=rgb(ART/'Ice_Rim.png')
    r,g,b=src.astype('i').transpose(2,0,1)
    canopy=((r-g>16)&(r>b-4))|((g-b>13)&(g>r-35))|((r-b>53)&(g>b+17))
    mask=cv.morphologyEx(canopy.astype(np.uint8)*255,cv.MORPH_CLOSE,np.ones((4,4),np.uint8))
    alpha=cv.GaussianBlur(mask,(3,3),.69)
    save('Primrose',np.dstack((src,alpha))[532:819,:406])

if __name__=='__main__':bed()
