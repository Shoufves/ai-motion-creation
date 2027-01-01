"""Two distant ink shapes, in the 560 x 800 stand camera."""
from math import sin
import cv2
import numpy as np
from PyQt5.QtGui import QPainter,QImage,QColor,QPainterPath
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen

SIZE=(560,800)
PAINT=dict(ink='#393f63',shade='#525473',arm='#404765',light='#dbd5db',
           leg='#9495b5',pink='#bf7d97',hair='#dedfec',blue='#a6b1ce')

# Side view. The far leg sits behind the weight-bearing ankle.
A=[
 ('leg','leg','M324 535 L350 541 Q327 610 313 709 L298 714 Q298 622 324 535 Z M361 535 L386 538 C395 593 372 662 378 715 L361 716 Q356 605 361 535 Z'),
 ('ink','leg','M299 701 Q314 703 333 721 Q336 726 327 727 L295 727 Z M361 704 Q380 708 406 728 L402 735 L358 735 Z'),
 ('shade','leg','M315 383 L390 383 Q382 478 387 557 L361 559 L350 453 C350 504 353 504 344 557 L317 555 Q335 508 326 490 Z'),
 ('light','still','M345 112 Q343 57 381 55 Q407 56 410 83 L418 96 L412 100 Q413 118 394 121 Q376 126 376 144 L383 162 L351 182 L333 166 Q357 150 350 131 Z'),
 ('ink','still','M345 154 Q370 144 381 155 Q386 180 400 202 Q403 220 390 246 L389 295 L319 310 Q347 267 328 213 Q321 179 345 154 Z'),
 ('pink','hem','M328 281 Q357 286 389 279 Q399 343 407 427 C371 443 319 449 270 426 L237 406 Q304 364 328 281 Z'),
 ('light','still','M356 141 Q331 148 321 162 Q306 186 303 225 L325 231 Q328 201 344 182 L351 150 Z'),
 ('arm','still','M304 214 L327 218 Q316 251 307 282 C300 307 298 335 300 354 L295 376 Q284 371 283 348 Q279 303 286 278 Z'),
 ('blue','hair','M348 93 C353 173 280 184 240 213 C193 246 191 233 165 269 Q171 236 212 206 L182 187 Q257 168 348 93 Z'),
 ('hair','hair','M319 84 C329 36 386 22 409 74 L392 82 Q370 133 331 156 C266 194 241 213 184 200 Q143 193 129 224 C127 178 182 187 206 174 C171 176 148 163 135 145 C179 187 293 151 319 84 Z'),
]
# Open back view. The near foot is under the right hip; the other rests further out.
B=[
 ('leg','leg','M308 522 L337 534 Q315 628 300 707 L286 716 Q287 636 308 522 Z M366 531 L398 536 Q388 629 386 716 L369 718 Q363 631 366 531 Z'),
 ('ink','leg','M286 703 L302 704 L317 727 L283 728 Z M368 706 Q386 707 409 729 L405 735 L366 735 Z'),
 ('shade','leg','M312 385 L407 397 Q391 498 397 560 L367 560 L353 444 Q345 514 332 558 L300 556 Z'),
 ('light','still','M333 93 Q369 57 400 88 L395 126 L367 139 Q368 154 399 159 Q432 166 436 245 L414 248 L386 192 L312 193 L290 244 L268 243 Q285 167 301 166 Q346 152 341 122 Z'),
 ('ink','still','M308 166 L325 158 L359 181 L390 156 L410 173 Q395 234 397 291 L324 308 Q333 259 310 215 Z'),
 ('arm','still','M273 228 L296 226 C277 303 268 297 241 360 L226 373 L230 344 Q268 260 273 228 Z'),
 ('pink','hem','M324 289 L397 281 Q415 364 437 422 C392 449 292 446 228 397 Q291 364 324 289 Z'),
 ('arm','still','M410 229 L432 224 Q446 273 446 325 L452 359 L446 381 Q433 368 433 348 Q422 296 410 229 Z'),
 ('blue','hair','M351 100 Q301 158 226 167 Q156 169 110 213 L168 195 Q233 244 326 167 Z'),
 ('hair','hair','M292 92 C303 23 396 19 404 89 Q397 130 354 151 C311 167 300 211 241 223 Q203 231 187 270 C197 226 208 217 232 201 C169 218 155 159 91 180 Q127 153 176 163 Q125 145 119 119 C195 162 272 146 292 92 Z'),
]


def s(a,b,x):
    q=max(0.,min(1.,(x-a)/(b-a)))
    return q*q*(3.-2.*q)


def pull(x,y,f,part):
    t=f-797.
    gust=s(34.,83.,t)-s(95.,160.,t)
    if part=='hair':
        q=s(343.,120.,x)*s(78.,151.,y)
        phase=t-.153*(332.-x)
        lift=24.*gust+14.*sin(phase*.071)+6.*sin(phase*.118+.03*y)
        return x-q*(.41*lift+4.*sin(phase*.094)),y-q*lift
    if part=='hem':
        q=s(290.,413.,y)*s(417.,204.,x)
        fold=11.*gust+7.*sin(.067*t+.011*x)
        return x-q*fold,y-q*.86*fold
    return x,y


class Cel:
    def __init__(self,variant='A'):
        self.paths=[]
        for ink,part,path in {'A':A,'B':B}[variant]:
            p=RecordingPen()
            parse_path(path,p)
            self.paths.append((QColor(PAINT[ink]),part,p.value))

    def draw(self,f):
        im=QImage(*SIZE,QImage.Format_RGBA8888_Premultiplied)
        im.fill(0)
        painter=QPainter(im)
        painter.setRenderHint(QPainter.Antialiasing)
        for ink,part,ops in self.paths:
            path=QPainterPath()
            for op,coords in ops:
                method={'curveTo':'cubicTo','qCurveTo':'quadTo','closePath':'closeSubpath'}.get(op,op)
                getattr(path,method)(*(a for pair in coords for a in pull(*pair,f,part)))
            painter.fillPath(path,ink)
        painter.end()
        buf=np.frombuffer(im.constBits().asstring(im.byteCount()),np.uint8).reshape(800,560,4)
        return cv2.GaussianBlur(buf,(15,15),2.55).tobytes()
