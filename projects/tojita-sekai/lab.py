"""Render the lake glow or a study of the light trails, without footage or music."""
import argparse
from pathlib import Path

import moderngl
from PIL import Image

ROOT = Path(__file__).resolve().parent / "source" / "分段制作"
CASES = {
    "lake": ("联修/终修/制作/radiance.glsl", 8260, 8282, 8263,
             "corona(p, f, 0.)"),
    "light": ("09/负片/streak.glsl", 10945, 11045, 10981,
              "voidfield(p, vec3(0.,0.,1.))"),
}
VERT = """#version 330
void main(){
    vec2 pos = vec2((gl_VertexID<<1)&2, gl_VertexID&2);
    gl_Position = vec4(pos*2.-1.,0.,1.);
}
"""
FRAG = """#version 330
uniform float f, W, H;
out vec4 color;
float ss(float a, float b, float x){
    float u=clamp((x-a)/(b-a),0.,1.);
    return u*u*(3.-2.*u);
}
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float sq(float x){return x*x;}
mat2 rot(float a){float c=cos(a), s=sin(a);return mat2(c,s,-s,c);}
"""
MAIN = """
void main(){
    vec2 p=(gl_FragCoord.xy-.5*vec2(W,H))/H;
    vec3 layer=EXPRESSION;
    color=vec4(clamp(layer,0.,1.),1.);
}
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("effect", choices=CASES)
    parser.add_argument("--frame", type=int)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    file, start, end, default, expr = CASES[args.effect]
    frame = default if args.frame is None else args.frame
    if not start <= frame <= end:
        parser.error(f"frame: {start}..{end}")
    out = args.out or Path(f"{args.effect}-{frame}.png")
    gl = moderngl.create_standalone_context(require=330)
    code = (ROOT / file).read_text(encoding="utf8")
    shader = gl.program(vertex_shader=VERT, fragment_shader=FRAG + code + MAIN.replace("EXPRESSION", expr))
    width, height = 960, 540
    for key, value in [("f", frame), ("W", width), ("H", height)]:
        shader[key].value = float(value)
    target = gl.simple_framebuffer((width, height), components=3)
    target.use()
    gl.vertex_array(shader, []).render(vertices=3)
    im = Image.frombytes("RGB", (width, height), target.read(components=3))
    with out.open("xb") as fp:
        im.transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(fp, "PNG")
    print(out)


if __name__ == "__main__":
    main()
