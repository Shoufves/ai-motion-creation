"""Original lettering for the two faces of the same mirror. Units are final pixels."""
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
OUT = Path("production/07/Prism/Type")
sys.path.insert(0, str(ROOT / "PV/runtime"))
import cv2 as cv
from fontTools.pens.basePen import BasePen
from fontTools.svgLib.path import parse_path

# Layers are registered to the same (410,390) baseline origin.
S = 4
COLD, ROSE, DEW, LIGHT = 1, 2, 3, 4
CENTRES = (112, 310, 439, 607, 829, 1020)
SPAN = 416

class Blade(BasePen):
    def __init__(self):
        super().__init__(None)
        self.rings = []

    def _moveTo(self, p):
        self.rings.append([p])

    def _lineTo(self, p):
        self.rings[-1].append(p)

    def _curveToOne(self, a,b,c):
        t = np.linspace(0,1,41)[1:,None]
        u = 1 - t
        self.rings[-1].extend(u**3*self._getCurrentPoint()+3*u*u*t*a+3*u*t*t*b+t**3*c)

    def _qCurveToOne(self, a,b):
        t = np.linspace(0,1,29)[1:,None]
        u = 1 - t
        self.rings[-1].extend(u*u*self._getCurrentPoint()+2*u*t*a+t*t*b)

def star(x,y,w,h):
    return (f'M{x-w},{y} q{w*.93},0 {w},{-h} q{w*.07},{h} {w},{h} '
            f'q{-w*.93},0 {-w},{h} q{-w*.07},{-h} {-w},{-h}Z')

class Type:
    def __init__(self,centre=None):
        self.origin = (centre-SPAN/2 if centre is not None else -90,-42)
        self.mat = np.zeros((384*S,(SPAN if centre is not None else 1280)*S,4),np.uint8)

    def __call__(self, d, delay=0, color=0):
        pen = Blade()
        parse_path(d,pen)
        pts = [np.round((np.array(r)-self.origin)*S).astype(np.int32)
               for r in pen.rings if len(r)>2]
        # Premultiplied coverage, writing phase, facet material, silhouette.
        col = (255, round(delay*32), color*50, 255) if color>=0 else (0,)*4
        cv.fillPoly(self.mat, pts, col)

    def cut(self,d):
        self(d,0,-1)

def gate(p):
    # 閉 : the slit crosses the counter of 才, not the surrounding rim.
    p('M12 31L41 45H88L98 33L119 49L109 55V119L88 125V52H35V256L12 264Z')
    p('M26 78H95V83H27Z M24 111H94V117H24Z',1)
    p('M124 40L146 45H194L205 31L229 49L218 55V238Q218 263 185 267Q185 248 157 245L157 242L184 242Q194 242 194 231V52H145V118L124 124Z',.45)
    p('M134 78H201V83H134Z M135 111H197V117H135Z',1.1)
    p('M48 159H156L168 141L188 159L184 164H50Z',1.4)
    p('M111 128L141 131L133 137V224Q133 246 104 250Q104 235 78 231V228H101Q111 229 111 220V181Q81 213 25 230L24 227Q76 200 97 160H111Z',1.65)
    p.cut(star(122,161,16,19))
    p('M12 264V227L21 214L17 253Z M218 56L229 49L218 72Z',1.45,DEW)
    p('M99 33L118 49L101 43L76 45Z M184 242L194 232L191 244L175 245Z',1.8,ROSE)
    p('M36 118V242L31 255L34 226Z M124 40L131 62V112L124 124Z',.35,COLD)
    p('M-17 163L68 160L74 163Z M188 159L240 160L191 161Z',1.65,LIGHT)

def vowel(p):
    # じ : a short oblique current, continuing under the next mora.
    p('M251 87Q280 79 288 99C289 107 264 179 281 196C295 212 321 205 353 185L362 179C346 206 305 236 272 216C246 201 267 125 264 102Q263 94 251 90Z')
    p('M313 113C333 115 345 123 345 135Q342 146 333 139Q326 125 313 116Z',1)
    p('M326 91C343 90 361 96 361 109Q358 118 350 113Q340 100 326 93Z',1.8)
    p('M282 204Q324 221 392 155Q337 215 282 212Z',1.8,DEW)
    p('M282 96L286 99L277 131L276 117Z M351 116L354 118L330 95Z',1,ROSE)

def syllable(p):
    # た
    p('M365 112Q398 125 434 104C444 102 453 108 450 114Q446 125 386 131Q373 131 365 115Z',.7)
    p('M402 76C412 73 434 78 431 87Q413 144 387 207C382 219 366 215 372 200C390 161 420 84 402 79Z')
    p('M434 143Q463 123 493 134Q510 148 492 152Q469 153 456 163L453 161L470 144Q458 139 434 146Z',1.25)
    p('M425 168Q417 204 491 190C509 190 513 206 499 208C458 218 410 211 422 168Z',1.45)
    p('M371 202L380 198L401 149Z M470 142L488 144L454 162Z',1.7,COLD)

def world(p):
    # 世 : the central joint is the aperture; the final horizontal is a drawn bow.
    p('M494 118H690L712 93L742 118L736 125H500Z',.0)
    p('M522 46L556 51L547 60V256L522 268Z',.2)
    p('M589 19L621 23L613 32V187L589 197Z M661 28L695 32L685 41V177L661 187Z',.6)
    p('M598 160H671V167H598Z',1.4)
    p('M536 235Q609 244 675 225L695 201L728 220Q649 250 536 241Z',1.65)
    p('M474 118L521 118L521 125L413 124Z M715 119L778 122L730 124Z',1.3,LIGHT)
    p('M589 19L597 -13L598 61L589 84Z M523 268L547 254L524 291Z M685 41L689 22L695 32Z',1.45,DEW)
    p('M522 125L547 107V120L522 136Z M661 166L685 143V165Z M673 225L695 201L690 221Z',1.7,ROSE)
    p('M586 121L599 110L613 114V130L595 139Z',1.3)
    p.cut(star(600.5,121.5,22,31))
    p('M579 121L593 119L602 98L600 111L594 121Z',1.9,COLD)
    p('M537 242Q609 254 682 234Q618 259 537 244Z',1.9,DEW)

def border(p):
    # 界 : paired uprights under the printed sky. The long tail crosses the lake.
    p('M761 41L788 52H886L897 38L921 54L910 63V143L889 149V59H783V143L761 149Z')
    p('M768 91H898V96H768Z M768 132H899V138H768Z M823 55H845V135H823Z',.7)
    p('M804 135H831Q796 184 702 204L701 201Q771 177 804 135Z',1.2)
    p('M842 135H849Q880 169 955 169L955 172Q939 176 935 195Q872 178 842 135Z',1.2)
    p('M790 173L816 178L811 188Q811 269 653 282L653 279Q786 262 790 200Z',1.7)
    p('M857 175L886 180L881 185V249L857 259Z',1.65)
    p('M761 41L783 52L770 64Z M856 226L880 204V211L857 245Z M719 197L769 179L758 186Z',1.7,DEW)
    p('M909 62L921 54L905 50L898 85Z M776 245Q739 266 661 278Q730 273 757 258Z',1.95,ROSE)
    p.cut(star(834,94,12,17))

def ending(p):
    # で : last downstroke becomes the near side of the flip.
    p('M927 88Q933 99 950 96L1066 76Q1088 74 1090 91Q1090 98 1072 97C1001 90 975 196 1050 200C1075 199 1086 222 1063 224C986 228 968 145 1025 97Q991 104 948 116Q931 122 925 89Z')
    p('M1040 123Q1073 127 1075 147C1075 157 1066 159 1061 151Q1052 133 1040 126Z',1)
    p('M1059 107Q1092 109 1096 126Q1097 139 1086 135Q1077 121 1059 110Z',1.8)
    p('M1058 200Q1086 204 1074 220L1062 211Q1009 210 998 167Q1017 206 1058 200Z',1.9,DEW)
    p('M927 89Q936 103 976 92Q941 111 927 100Z',.75,ROSE)

def latin(p):
    # High contrast English cut: T arm threads a loop over the j, i and t.
    p('M1 111Q8 82 10 41C107 27 203 65 321 29L321 33Q250 66 121 57L121 191Q121 228 161 228V233H47V229Q91 228 91 199V54C43 46 21 62 5 111Z')
    p('M2 111L10 41L21 44L6 97Z M115 197L121 154V215L109 224Z',0,DEW)
    p('M149 173C149 88 265 88 265 173C265 259 149 259 149 173Z M174 173C174 246 240 255 240 173C240 93 174 94 174 173Z')
    p('M273 114L314 109V225Q314 303 189 294L189 291Q290 290 290 227V129Q290 119 273 118Z')
    p(star(302,80,17,24))
    p('M189 293Q273 292 300 259Q270 303 189 295Z',0,ROSE)
    p('M327 114L366 109V211Q366 229 385 229V233H325V229Q343 229 343 216V133Q343 118 327 118Z')
    p('M343 80L355 66L367 80L355 94Z',0,DEW)
    p('M348 114Q398 112 413 65H417V110L469 110L459 116H417V203Q417 245 453 217L455 220C431 249 393 238 393 206V116H348Z')
    a='M457 206C457 166 508 176 528 158C533 92 476 105 485 137Q487 154 473 153C441 153 473 90 529 114Q551 122 551 156V212Q550 235 571 222L572 225Q544 251 529 218C509 249 457 242 457 206Z M528 164Q521 169 501 175C464 186 489 259 522 216Q529 207 528 185Z'
    p(a)
    # The spine of S turns in on itself; far face through a four-cusp counter.
    p('M733 80C727 7 582 40 669 108C690 124 757 138 753 186C749 251 646 243 613 224L607 169H611C632 269 783 226 705 170C682 153 618 137 618 94C618 28 694 28 729 45L745 29L739 80Z')
    p('M628 82C639 47 683 34 721 44Q692 36 664 51Q644 58 628 82Z M717 155L744 158Q725 134 674 111Z',0,COLD)
    p.cut(star(685,140,14,22))
    p('M620 224Q679 261 793 209Q676 269 604 226Z',0,DEW)
    p('M785 172C785 245 844 242 859 201L863 202C847 262 762 243 762 173C762 87 865 87 865 171Z M785 166H840C843 98 785 96 785 166Z')
    p('M860 64L899 56V166L936 128Q948 115 923 114V110H974V114Q954 114 920 151L949 205Q964 232 1008 247Q957 245 935 221L905 166L899 174V214Q899 228 914 229V233H857V229Q876 229 876 209V78Q876 67 860 67Z')
    # Re-use the engraved a counter, not a substitute alphabet.
    from fontTools.pens.transformPen import TransformPen
    pen=Blade()
    parse_path(a,TransformPen(pen,(.807,0,0,1,601,0)))
    cv.fillPoly(p.mat,[np.round((np.array(r)-p.origin)*S).astype(np.int32) for r in pen.rings],(255,0,0,255))
    p('M1067 114L1101 109V214Q1101 228 1122 229V233H1066V229Q1080 228 1080 214V130Q1080 117 1067 117Z')
    p(star(1090,80,16,23))
    p('M938 220Q972 260 1099 252Q980 270 938 220Z',0,ROSE)
    p('M112 95L121 83V97L91 137L91 118Z M737 80L745 29L736 28L729 71Z M877 82V64L899 56Z',0,ROSE)
    p('M291 121L314 109L291 157Z M416 65V109L402 109Z M1080 205L1101 188V201Z',0,COLD)

def masters():
    jp = []
    for f,x in zip((gate,vowel,syllable,world,border,ending),CENTRES):
        mask=Type(x)
        f(mask)
        jp.append(mask.mat)
    en=Type()
    latin(en)
    return np.hstack(jp[:3]),np.hstack(jp[3:]),en.mat

if __name__=="__main__":
    OUT.mkdir(parents=True,exist_ok=True)
    a,b,en=masters()
    ja=np.zeros_like(en)
    for i,x in enumerate(CENTRES):
        m=(a if i<3 else b)[:,i%3*SPAN*S:(i%3+1)*SPAN*S]
        off=(90+x-SPAN//2)*S
        t=ja[:,max(0,off):min(off+SPAN*S,ja.shape[1])]
        m=m[:,max(0,-off):max(0,-off)+t.shape[1]]
        t[m[...,3]>0]=m[m[...,3]>0]
    mask=cv.resize(np.vstack((ja,en)),(1280,768),interpolation=cv.INTER_AREA)
    col=np.array([(252,253,255),(146,198,251),(255,143,191),(139,253,238),(201,242,255)])
    rgb=col[np.clip(np.round(mask[...,2]/50).astype(int),0,4)]
    img=(rgb-(255-mask[...,3:4])/255*(rgb-(4,23,84))).astype(np.uint8)
    cv.imwrite(str(OUT/'Cuts.png'),img[...,::-1])
