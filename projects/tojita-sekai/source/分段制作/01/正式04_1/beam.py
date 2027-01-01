"""Render the shot 07 revision against the locked 0104 camera and timing."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.with_name('正式04')
sys.path.insert(0, str(SOURCE))
import sunlight

OUT = sunlight.PROD.with_name('Final04_1')
MOTION = OUT / 'Motion'
FILM = OUT / 'Film'


def assemble():
    original = (SOURCE / 'sunprint.glsl').read_text(encoding='utf8')
    patch = (HERE / 'electric.glsl').read_text(encoding='utf8')
    start = 'vec3 electricSun('
    end = 'vec3 portrait('
    assert original.count(start) == original.count(end) == patch.count(start) == 1
    first, last = original.index(start), original.index(end)
    assert first < last
    MOTION.mkdir(parents=True, exist_ok=True)
    (MOTION / 'sunprint.glsl').write_text(original[:first] + patch + '\n' + original[last:], encoding='utf8')
    sunlight.HERE = sunlight.FILM = MOTION
    sunlight.DELIVERY = FILM if '--release' in sys.argv else MOTION


def main():
    if sys.argv[1] == 'verify':
        # The rail dependency prepends 03, which also has a proof.py.
        sys.path.insert(0, str(SOURCE))
        import proof
        assert sys.argv[2].isidentifier()
        proof.DELIVERY = FILM
        proof.verify(sys.argv[2], master=True, overview=True)
        return
    assemble()
    if '--release' in sys.argv:
        sys.argv.remove('--release')
    if '--master' not in sys.argv:
        sys.argv.append('--master')
    sunlight.main()


if __name__ == '__main__':
    main()
