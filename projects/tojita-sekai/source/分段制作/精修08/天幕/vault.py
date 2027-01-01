"""Inject only the interstitial sky into the two locked 06 camera moves."""

def vault(stage):
    from veil import read, R, V, FIVE, HERE, register, revise
    def open_shader(key):
        src = read(R / (key + '.frag'))
        return revise(src, [
            ('//sky05', read(FIVE / 'sky05.glsl')),
            ('//paper', read(V / 'paper.glsl')),
            ('void main(){', read(HERE / 'shell.glsl') + '\nvoid main(){'),
        ])
    first = open_shader('rift')
    at = first.index('    sky=mix(sky,vault,opened);')
    first = first[:at] + read(HERE / 'approach.glsl') + '\n' + first[at:]
    register(stage, 'rift', first)
    second = open_shader('inturn')
    at = second.index('    float st=.58')
    end = second.index('    float white=ss(', at)
    second = second[:at] + read(HERE / 'passage.glsl') + '\n' + second[end:]
    register(stage, 'inturn', second)
