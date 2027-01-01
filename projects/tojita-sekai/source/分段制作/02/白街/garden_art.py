"""Split the hand-painted seat into rooted flower, loose petal and clean plate."""
from pathlib import Path

import cv2 as cv
import numpy as np

ART = Path("production/02/WhiteStreet/Art")


def write(name, image):
    assert cv.imwrite(str(ART / (name + ".png")), image)


def separate():
    image = cv.imread(str(ART / "Still.png"))
    h, w = image.shape[:2]
    assert (w, h) == (1672, 941)
    y, x = np.mgrid[:h, :w].astype("f4")
    b, g, r = cv.split(image.astype("f4"))
    flower = (x > 800) & (x < 1197) & (y > 305) & (y < 554)
    stem = (x > 805) & (x < 976) & (y > 488) & (y < 742)
    petal = (x > 1002) & (x < 1154) & (y > 689) & (y < 769)
    flower = np.clip((r - b + 35) / 72, 0, 1) * flower
    stem = np.clip((g - b + 23) / 88, 0, 1) * stem
    stem *= (y < 670) | ((abs(x - (878 + (735-y)*.132)) < 8)
                         & (y < 736.4 - .512*(x-878)))
    petal = np.clip((r - b + 29) / 56, 0, 1) * petal
    bloom = np.maximum(flower, stem)
    # Discard highlights on the screws and the paint in the same hue range.
    for mask, px, py in ((bloom, 1010, 443), (petal, 1073, 742)):
        labels = cv.connectedComponents(cv.dilate((mask > .08).astype("uint8"),
                                                   np.ones((4, 4), "uint8")))[1]
        mask[labels != labels[py, px]] = 0
    # Reproject neighbouring wood along the slats; heal only the gap at the stem.
    hole = cv.dilate((bloom > .03).astype("uint8"), np.ones((9, 9), "uint8"))
    shadow = np.zeros_like(hole)
    cv.fillPoly(shadow, [np.int32([(981,742), (1015,711), (1105,709), (1138,685),
                                   (1155,705), (1120,760), (1055,782), (1001,766)])], 1)
    base = image.copy()
    for dirty, dx, slope, fade in [(hole * (y < 559), 376, .449, 13),
                                    (shadow, 96, .862, 6)]:
        ramp = cv.GaussianBlur(cv.dilate(dirty.astype("f4"), np.ones((fade*2,)*2, "uint8")),
                               (0, 0), fade*.45)
        src = cv.remap(image, x - dx, y + dx * (slope - .00016 * (x - 1020)
                                                 + .00022 * (y - 466)), cv.INTER_CUBIC,
                       borderMode=cv.BORDER_REFLECT_101)
        base = np.uint8(np.clip(base + ramp[...,None]*(src.astype("f4")-base), 0, 255))
    stemfill = cv.remap(image, x - 27, y + 13.62, cv.INTER_CUBIC)
    area = cv.GaussianBlur(hole.astype("f4"), (0, 0), 1.5)[..., None]
    area *= np.clip((y - 640)/28, 0, 1)[..., None]
    base = cv.inpaint(base, (hole * (y >= 537)), 6, cv.INPAINT_TELEA)
    base = np.uint8(base*(1-area) + stemfill*area)
    write("StillBase", base)
    for name, mask in (("Bloom", bloom), ("Flake", petal)):
        body = (mask >= .97).astype("uint8")
        rgb = cv.dilate(image * body[..., None], np.ones((5, 5), "uint8"))
        rgb[body > 0] = image[body > 0]
        rgb[(mask > .1) & (rgb.max(axis=2) == 0)] = image[(mask > .1) & (rgb.max(axis=2) == 0)]
        write(name, np.dstack([rgb, np.uint8(np.clip(mask * 255 + .5, 0, 255))]))


def avenue():
    """Irregular islands follow the joints, not a symmetrical garden border."""
    plate = cv.imread(str(ART / "Avenue.png")).astype("f4")
    side = cv.imread(str(ART / "Wayside.png"), -1).astype("f4")
    alpha = side[:, :, 3] = np.clip((side[:, :, 3] - 4) / 238, 0, 1)
    side[:, :, :3] *= alpha[:, :, None]
    mip = [side]
    for i in range(4):
        mip.append(cv.resize(mip[-1], None, fx=.5, fy=.5, interpolation=cv.INTER_AREA))
    h, w = plate.shape[:2]
    y, x = np.mgrid[:h, :w].astype("f4")
    # x centre, y contact, width, relative height, sprite crop, slope and shade.
    beds = [
        (328, 575, 278, .42, 1570, 75, -.035, .85),
        (185, 574, 223, .34, 121, 1550, -.022, .90),
        (514, 568, 151, .22, 40, 1580, -.07, .93),
        (634, 562, 128, .24, 1500, 150, -.039, 1),
        (746, 559, 97, .25, 120, 1250, -.025, .99),
        (1245, 571, 149, .36, 150, 1550, .06, .98),
        (1206, 573, 86, .15, 600, 0, .06, .97),
        (1650, 644, 312, .32, 130, 1640, .14, .89),
        (1542, 630, 89, .39, 119, 1560, -.10, .86),
        (1320, 596, 143, .32, 1490, 0, .09, .88),
        (1274, 603, 176, .14, 185, 1620, .07, .94),
        (1653, 688, 237, .39, 105, 1440, -.22, 1),
        (113, 599, 280, .20, 1650, 70, -.03, .96),
        (13, 616, 165, .25, 1480, 460, -.03, 1),
        (870, 583, 166, .16, 330, 1490, .036, .97),
        (995, 575, 74, .26, 90, 1370, .08, 1),
        (875, 615, 143, .32, 1500, 97, -.05, 1),
        (918, 627, 99, .26, 1470, 180, .06, .94),
        (356, 867, 306, .21, 1510, 20, -.28, 1),
        (629, 823, 252, .35, 190, 1480, -.012, 1),
        (485, 853, 274, .40, 1530, 0, -.2, .98),
        (60, 993, 523, .54, 70, 1490, -.16, .83),
        (354, 983, 526, .34, 1660, 120, -.16, .97),
        (52, 974, 402, .41, 1610, 170, -.18, .89),
        (1672, 872, 315, .52, 0, 1450, -.32, .95),
        (1550, 911, 302, .38, 180, 1560, -.46, .91),
        (1620, 975, 558, .32, 52, 1590, -.26, .91),
    ]
    for cx, cy, span, ht, u, v, pitch, sun in sorted(beds, key=lambda t: t[1]):
        left, right = max(0,int(cx - span*.72)), min(w,int(cx + span*.63))
        top, bottom = max(0,int(cy-span*(ht*1.3 + abs(pitch)))), min(h,int(cy+span*(ht*.45+abs(pitch))))
        area = np.s_[top:bottom, left:right]
        px, py = (x[area]-cx)/span, (y[area]-cy)/span
        ground = py-pitch*px
        # Cast the leaf shapes across the paving toward the left.
        shade = np.clip(np.minimum(.53-abs(px+.046), .20-abs(ground*.6)),0,.09)/.09
        shade *= np.exp(-((ground-.018)/(.092*ht+.006))**2)
        level = min(4, max(0, round(np.log2(np.sqrt(abs(v-u)*720/ht)/span)-.66)))
        s = 2**level
        shadow = cv.remap(mip[level][:,:,3], (u+(px+.5+ground*2.9)*(v-u))/s, (769-ground*4400/ht)/s,
                          cv.INTER_LINEAR)
        sheen = (.30*shade + .19*cv.GaussianBlur(shadow*(ground>0), (0,0), span*.004+.4))
        board = plate[area]
        board *= 1-sheen[:, :, None]*np.float32([.31,.75,.95])
        row = cv.remap(mip[level], (u+(px+.5)*(v-u))/s, (760+ground*780/ht)/s, cv.INTER_LINEAR)
        edge = np.clip((.50-np.abs(px))/.106,0,1) * np.clip((.13-ground)/.063,0,1)
        a = row[:, :, 3:4]*edge[:, :, None]
        rgb = row[:, :, :3]*edge[:, :, None]
        rgb = rgb*np.float32([.83,.91,.96])*sun + a*np.float32([39+86*(1-sun),24,20])
        board[:] = board*(1-a) + rgb
    write("AvenueWild", np.uint8(np.clip(plate,0,255)))


if __name__ == "__main__":
    separate()
    avenue()
