"""Rebuild the runtime while keeping world geometry in the owner's local ZIP."""
import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from motion import frames

ROOT = 'data/starpark/function/'
NUMBER = r'-?\d+(?:\.\d+)?'
XYZ = rf'({NUMBER} {NUMBER} {NUMBER})'
TEMPLATE = Path(__file__).with_name('runtime.mcfunction.in')


def anchors_from(pack):
    def read(name):
        return pack.read(ROOT + name + '.mcfunction').decode()

    anchors = {}

    def take(name, prefix, keys):
        points = re.findall(prefix + XYZ, read(name))
        if len(points) != len(keys):
            raise ValueError(f'Unexpected anchor count in {name}')
        anchors.update(zip(keys, points))

    take('active', 'execute positioned ', [
        'maze_entry', 'star_0', 'star_1', 'star_2', 'maze_exit',
        'kid_0_pad', 'kid_1_pad', 'kid_2_pad', 'kid_3_pad',
    ])
    take('tick', 'positioned ', ['center'])
    take('w/start', 'summon pig ', ['seat_0', 'seat_1', 'seat_2'])
    for key, name in [('w', 'wheel'), ('h', 'horse')]:
        take(key + '/wait', 'positioned ', [name + '_pad'])
        take(key + '/end', 'run tp @s ', [key + '_end' + str(i) for i in range(3)])
        take(key + '/p0', rf'tp @e\[tag=sb{key}0,distance=\.\.62\] ', [key + '_origin'])
    for i in range(4):
        take(f'sbkid{i}/start', 'summon pig ', [f'kid_{i}_start'])
        take(f'sbkid{i}/end', 'run tp @s ', [f'kid_{i}_end'])
    return anchors


def runtime(anchors):
    template = TEMPLATE.read_text(encoding='utf-8')
    template = re.sub(r'\{\{(\w+)\}\}', lambda m: anchors[m[1]], template)
    for section in template.split('# file ')[1:]:
        name, commands = section.strip().split('\n', 1)
        yield name, commands.splitlines()
    yield from frames(anchors)


def build(source, target=None):
    with ZipFile(source) as src:
        names = src.namelist()
        if len(names) != len(set(names)) or any('/debug/' in n or 'devreset' in n for n in names):
            raise ValueError('Expected a clean release pack')
        for name in ('apply', 'build'):
            if b'starpark:state checked' not in src.read(ROOT + name + '.mcfunction'):
                raise ValueError('Missing installation guard')
        generated = {
            ROOT + name + '.mcfunction': ('\n'.join(lines) + '\n').encode()
            for name, lines in runtime(anchors_from(src))
        }
        expected = {n for n in names if n.startswith(ROOT)} - {
            ROOT + 'apply.mcfunction', ROOT + 'build.mcfunction'
        }
        if expected != generated.keys():
            raise ValueError('Runtime file set does not match the local site pack')
        if target is None:
            mismatch = [n for n, data in generated.items() if src.read(n) != data]
            if mismatch:
                raise ValueError(f'{len(mismatch)} different functions, first {mismatch[0]}')
        else:
            with ZipFile(target, 'x', ZIP_DEFLATED, compresslevel=8) as dst:
                for name in names:
                    dst.writestr(name, generated[name] if name in generated else src.read(name))
        return len(generated)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('source', type=Path)
    cli.add_argument('--output', type=Path)
    args = cli.parse_args()
    print(build(args.source, args.output), 'runtime functions')
