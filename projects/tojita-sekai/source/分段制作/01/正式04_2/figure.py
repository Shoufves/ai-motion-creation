"""Render a posed cel from the original layered vector drawing."""
from pathlib import Path
from math import sin
from xml.etree import ElementTree as ET

import numpy as np
import cv2
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from PyQt5.QtGui import QImage, QPainter
from PyQt5.QtSvg import QSvgRenderer

HERE = Path(__file__).resolve().parent
SIZE = (560, 800)
ET.register_namespace('', 'http://www.w3.org/2000/svg')


def smooth(a, b, x):
    t = min(1., max(0., (x-a)/(b-a)))
    return t*t*(3.-2.*t)


def wind(f, layer, x, y):
    # Every wisp has its own travel time; the scalp and belt are fixed.
    x += (-4.*smooth(176.,64.,y)+6.*smooth(167.,279.,y)-6.*smooth(308.,512.,y))
    y += 3.5*smooth(41.,100.,y)*smooth(161.,109.,y)
    t = f-797.
    impulse = smooth(29., 75., t)-smooth(82., 164., t)
    if layer == 'hem':
        reach = smooth(298., 439., y)
        side = smooth(422., 247., x)
        d = t-.16*(415.-x)
        push = 10.+10.*sin(.084*d)+3.*sin(.21*d)+15.*impulse
        fold = 5.*sin(d*.133)-.30*push
        return x-reach*(.4+.6*side)*push, y+reach*side*fold
    if layer == 'loose':
        reach = smooth(129., 239., y)
        return x+reach*(5.*sin(.144*t)-8.*impulse), y+reach*(7.*sin(.12*t)-5.*impulse)
    if layer not in ('locks','fringe','deep'):
        return x,y
    delay = {'locks': 0., 'deep': 11., 'fringe': -7.}[layer]
    reach = smooth(351., 99., x)*smooth(74., 166., y)
    local = t-(341.-x)*.161-delay
    gust = sin(.086*local)+.47*sin(.167*local+.02*y)
    lift = 25.*impulse+13.*gust+9.*sin(.054*t+.025*x)
    return x-reach*(.32*lift-8.*sin(local*.122)), y-reach*lift


class Cel:
    def __init__(self):
        self.svg = ET.parse(HERE/'back.svg').getroot()
        self.paths = []
        for group in self.svg.findall('.//{*}g'):
            if not group.get('id'):
                continue
            for p in group:
                pen = RecordingPen()
                parse_path(p.get('d'), pen)
                self.paths.append((p, group.get('id'), pen.value))
        # Fixed tooth in the watercolor, independent of the moving film grain.
        rng = np.random.default_rng(1042)
        field = np.zeros(SIZE[::-1],np.float32)
        for step,opacity in [(1,3.1),(3,2.2),(10,1.9),(28,1.7)]:
            mat = rng.normal(0.,opacity,(800//step,560//step)).astype(np.float32)
            field += cv2.resize(mat,SIZE,interpolation=cv2.INTER_CUBIC)
        self.grain = np.int16(np.rint(field))

    def draw(self, f):
        prefix = {'moveTo':'M', 'lineTo':'L', 'curveTo':'C', 'qCurveTo':'Q', 'closePath':'Z', 'endPath':''}
        for path, layer, points in self.paths:
            tokens = []
            for op, coords in points:
                tokens.append(prefix[op])
                for pair in coords:
                    tokens.append('%.2f %.2f' % wind(f, layer, *pair))
            path.set('d', ' '.join(tokens))
        svg = QSvgRenderer(ET.tostring(self.svg, encoding='utf8'))
        assert svg.isValid()
        image = QImage(*SIZE, QImage.Format_RGBA8888_Premultiplied)
        image.fill(0)
        painter = QPainter(image)
        svg.render(painter)
        painter.end()
        buf = np.frombuffer(image.constBits().asstring(image.byteCount()),np.uint8).reshape(800,560,4).copy()
        y,x = np.where(buf[:,:,3]>0)
        pixels = buf[y,x].astype('int16')
        ink = pixels[:,:3]+self.grain[y,x,None]*pixels[:,3:]//255
        buf[y,x,:3] = np.clip(ink,0,pixels[:,3:])
        return buf.tobytes()
