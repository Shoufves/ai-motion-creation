"""Light Script: named ink separations, per material and movement. No grade on the movie."""
from atelier import Stage

# Keys are the names in the existing copper plates. Colours within a row run
# from engraved recess to mid-tone to face to the brightest unprinted edge.
PRINT={
 'jade':'032445 007a86 52faca e2fffb',
 'sea':'071650 044fe4 17d3f1 efffff',
 'salt':'0b2562 4689d7 99f9e2 f5ffff',
 'bay':'082658 1964d9 89c4fa f7ffff',
 'ultra':'091547 0f33c1 447bff d7fff4',
 'rose':'180e62 df116e ff70a9 fff5ff',
 'sun':'081e6c 1363d0 05e4c8 effffa',
 'lemon':'003461 32d0cb b7ffdf feffff',
 'lilac':'0a1545 5c3bcc c198ff f8f0ff',
 'noir':'041338 0b245c 1848aa 7bc9fb',
 'light':'75caf4 cef5ff f3faff ffffff',
 'warm':'5e1b74 ff4790 ffacda ffeffa',
 'white':'061e46 465f94 e5eeff ffffff',
 'flame':'171662 990f83 f9358e ffc6df',
 'ink':'041644 0535ac 23e4d7 f1fffc',
 'peach':'522074 f74798 ffaaca fff2fb',
 'jade2':'073b54 008baa 5fffc3 f1fff7',
 'dusk':'071958 5334cd d640c4 ffaacb',
 'negative':'f4fbff 69ffda 113498 050c33',
 'chalk':'edffff 50f1cf 1351df 061e47',
 'deep':'051538 09236e 113fae 0d77f4',
 'cel':'07102f 11235d 284e9b 90add6',
 'pole':'110f58 313bdf 2de5dd f4fff8',
 'pollen':'161569 da1d7a ff62af ffe9fb',
 'royal':'0a1752 1f3ec3 6382fe caecff',
 'milk':'5ddaee 98ffe0 dcfffb ffffff',
 'peacock':'081752 103c9b 0ccec4 82ffd3',
 'lake':'132c85 3f31d1 b267ff ffd6ff',
 'cedar':'031034 0f2662 113baa 547bff',
 'porcelain':'0b2855 8fa2e1 e4f2ff ffffff',
 'cerulean':'061c4b 005fb9 00d5de e4fffe',
 'saffron':'351273 c0077c ff5daa fff3fa',
 'eclipse':'061133 0b2356 132f8f 144bdc',
 'void':'05102b 0c1b43 0d256e 122676',
 'shale':'051e43 0753a1 0bc9aa d5ffed',
 'electrum':'0a1c55 005fc9 22fac5 c9fff6',
 'sol':'f8feff ff8ccc e41f79 172056',
 'sky':'072450 247bf1 9de9fa f1ffff'
}
# Inline process plates: waterline, foil, serif of light, silhouettes.
SPECIAL={
 '1a0b45 85344d ff8905 fff8ab':'06266a 410fa1 f72c88 ffd3f2',
 'a1f3e4 c3fff6 fffda7 fff6c6':'4cd4ee 8ffff1 eafffc ffffff',
 'ffd474 ffa35b fff4c1 fff3d3':'ff9cce fb56a9 dee7ff f6ffff',
 'b2e7eb f1fcd8 fffbe1 fff5cf':'88e7f5 cffffb effcff ffffff',
 '296ed1 63b5ee 8bede6 fcfad8':'1766cc 57acff 86fce6 f0ffff',
 'fbe6bf fff9d3 fffff4 92eef2':'aad2ff e7fcff ffffff 78f8ec',
 '04163f 1d5ec6 b9e2ff fffbed':'032257 1f61da c3eeff ffffff',
 'f01230 961344 ff6e28 fdd79e':'e71d6a 962469 ff63ad fff1fa',
 'c90535 fe1743 ff9229 fff6a1':'1442cb 008cd5 2de8c7 eeffff',
 '331680 8a39d7 e42695 ffb75f':'072b82 4558df d82ec1 ff8aba',
 'ff922f ffd645 fffac1 fffff1':'0487bd 25f6c8 effff3 ffffff',
 'f8d3ac ffe8bd fff1ce fff9dc':'90cdfa c6ecff e0faff f8ffff',
 '2f0945 9a163f f94310 ffd019':'121451 4319a6 f1469c ffbbdf',
 '400a3b b12265 f42149 ffe268':'06276b 342ab0 fa3a98 ffcae8',
 '130b4e 4d1646 ff4425 fff158':'0b1761 053692 00c5ca 9bffda',
 '290838 e31337 ffa717 ffffc5':'08145a da126b ff81c3 fff8fc',
 '0f092b 15114f 231864 343699':'05183b 08266a 132f9e 3366db',
 '7e114c f82849 ff6a58 ffd6a2':'491277 fc1b91 ff7fa6 ffdff8',
 'c64c04 ffaa0d fffc27 fffdd7':'371cc3 844cff d57cfc fff3ff',
 'fff7da fff4d7 ffc292 ff8f91':'fbfeff e7f8ff c4defe ff8ac6',
 'fff8d9 ffe18b f7784c e93656':'fcffff 97fce5 308dff 1724a9',
 'fff6e4 b9ecea fff9d3 ffd068':'f6ffff 9aeef9 e4fff5 ff89bd',
 '0b1e67 379dce fff2c7 fffff7':'0b1e67 379dce e0f5ff ffffff',
 '095fb0 39c9ea ffa556 fff6d1':'064cbf 39c9ea fd80d1 e5fffd',
 '5486c8 8ddcfe f5fee6 fffadc':'5486c8 8ddcfe f5feff ffffff',
 '92bfd8 cfe8fa f6feff fffed4':'92bfd8 cfe8fa f6feff f9ffff',
 '561670 187fff 84ffef fffde1':'481b92 187fff 84ffef ffffff'
}
SOLIDS={
 'fee7b9':'ecffff','08183c':'05153e','161335':'061848','f7f0d1':'f2ffff',
 'fff5d2':'eaffff','fff2ba':'e2ffff','071134':'05194b','fe1f53':'ff448b',
 'f5c765':'82fce1','ebe9cc':'dbf7fc','ffe6bd':'f5faff','160e48':'131d65',
 '110e35':'061141','fff8cd':'efffff','fff4cc':'ebf9ff','ffd161':'a0fff2',
 'fffae6':'f1ffff','fbfbd5':'eaffff','fffff5':'faffff','fd2757':'fe4a99',
 'fcf2cb':'c6fffa','ff941e':'fe368b','fff6df':'f1ffff','ff6254':'ff5d94',
 'fff7a8':'affeec','ffae77':'ff91ca','ffbe23':'48fee1','fffadf':'f8ffff',
 'fe2150':'fd297d','230968':'1b24cb','ef7105':'008ca8','fffada':'ebffff',
 'ee605b':'ed5593','fc4642':'ff418b','f94644':'ff519e','fdf7d5':'feffff',
 'ffbf15':'907bff','fa2e57':'ff268a','f6ffea':'f2fffc'
}

def tint(f,layer,old):
    # The shell, the turned palm and the flower share the same ink. The
    # enclosed droplet is rose against mint, the second exposure inverts it.
    if layer=='anther':
        return {'warm':'05678d 39fed2 b5fdea ffffff',
                'lemon':'041a55 0094cb 3effd9 fbffff',
                'sun':'372683 ff3278 f7bddf ffffff'}[old]
    if layer.startswith('petal') and f<3731:
        if old=='sun':return '301455 eb327f ff95d3 ffe5f8'
        if old=='flame':return '141060 9c127c f74398 ffffff'
    if f<3665 and old=='sun':return '0f3458 00819a 44fed4 f7ffff'
    if 3788<=f<3827 and old=='sun':return '0e3399 0b70e6 35f6c8 f8ffff'
    if 3928<=f<3994 and old=='electrum':return '40125c d72485 ff68b7 fff4fe'
    if 3994<=f<4048 and layer=='sail' and old=='electrum':
        return '060e51 e61677 ff56a5 ffe7ee'
    if 4069<=f<4139 and old=='sun':return '1b1360 ac238c ff62b3 ffe5f6'
    if f>=4139 and old=='sun':
        return '0b225f 027ec5 0bfaba ffffff' if layer=='breakwater' else '271362 a82594 ff6aaf ffe7fd'
    if f>=4209 and layer=='Thread' and old=='white':return '091951 647bcc cafcff ffffff'
    return PRINT.get(old,SPECIAL.get(old,SOLIDS.get(old,old)))

class Ice(Stage):
    def plate_source(self,name):
        return super().plate_source(name).replace('#version 330','#version 330\n#define FROST',1)

    def start(self,bg):
        super().start(SOLIDS.get(bg,bg))

    def draw(self,name,t,palette,*args,**kw):
        super().draw(name,t,tint(self.frame,name,palette),*args,**kw)
