"""Regenerate the 'Included applications' section of README.md from live build
data (tools/build_store.py).  Run:  python tools/gen_readme_table.py"""
import importlib.util
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location('bs', os.path.join(HERE, 'build_store.py'))
bs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bs)

SUB = {
    'Utilities & System Tools': [
        'godmode9', 'fbi', 'homebrew launcher', 'homebrew menu', 'checkpoint',
        'jksm', '3dshell', 'universal-updater', 'ftpd', '3dsident',
        'notepad3ds', 'recovery tool', 'fastplaycoin', 'bootntr selector',
        'tiksweep', 'updatesuppressor', 'notifymii', 'quick reboot',
        'luma3ds updater', 'dsp1', '3dscontroller', 'cthulhu',
        '3ds storefront', 'thenaya', 'tinyformat', 'tikdevil', 'pomegranate',
        'hshop (3hs)', 'firmmux', 'nsa', 'cement', 'ftb', 'glyph3d',
        '3dsdirstat', 'localsend 3ds', 'speedyftp', '3ds drop', 'padtest',
        'uc2 calibrations', 'sysmon', 'gamevault exporter', '3dsdl',
        'fire tv remote', 'roku remote 3ds', 'plustendo', 'comet',
        'pictorelay', 'tor3ds', '3ds recorder', 'bandolero 3ds',
        'nightclock', 'resharp3ds', 'tomodachi life save editor',
    ],
    'Emulators & Retro Gaming': [
        'retroarch', 'mgba', 'twilight menu', 'snes9x', 'picodrive',
        'daedalusx64', 'gameyob', 'vice3ds', 'ctr64', 'limeplayer',
    ],
    'Save Managers & Sync': [
        'jksm', '3ds savesync', 'romm save sync', 'cloudpoint', 'daemoon',
    ],
    'Media Players & Streaming': [
        'fourthtube', 'video player', 'ctrmus', 'gytb', 'plex3ds', 'dualplex',
        'streamu', 'canary music', 'clouds music', 'spotify3ds', 'spotibacan',
        'cyberplayer', 'pandaflow', 'szmy', 'mivf', 'topos', '3dsoundshell',
        '3dstp', 'descry',
    ],
    'Messaging & Social': [
        'line for 3ds', 'friendmii', 'aurorachat', 'noteroom', 'whats3ds',
        'aahead', 'chatnow', 'dingplay', 'tricord', 'indigo',
    ],
    'Web & Reading': ['ao3 on 3ds', 'lynx', 'booru3ds', '3ds google maps'],
    'Games & Playable': [
        'retrobrew', 'pocketpkmn', 'scratch everywhere',
        'ctgp-7 mod manager', 'ctgp-7 launcher', 'magic draw',
    ],
    'Creative & Customization': [
        'anemone3ds', 'magic draw', 'pixelpix', 'cybercamera',
        'pocket compiler',
    ],
    'CFW & Firmware Tools': [
        'godmode9 cart fixer', 'omni10', 'auroraos installer',
        '3dsrpc luma plugin', 'satellazone', 'level256 installer',
    ],
}
GROUP_ORDER = list(SUB) + ['More Tools']


def classify(title):
    t = title.lower().strip()
    for group, keys in SUB.items():
        for k in keys:
            if t == k or t.startswith(k):
                return group
    return 'More Tools'


def describe(e):
    kinds = set()
    for key, script in e.items():
        if key == 'info':
            continue
        for a in script.get('script', []):
            t = a.get('type')
            if t == 'installCia':
                kinds.add('CIA')
            elif t == 'downloadFile' and a.get('output', '').startswith('%3DSX%/'):
                kinds.add('3DSX')
            elif t == 'downloadFile' and '/luma/payloads' in a.get('output', ''):
                kinds.add('FIRM')
            elif t == 'extractFile' and '/luma/titles' in a.get('output', ''):
                kinds.add('Luma title patch')
            elif t == 'extractFile':
                kinds.add('ZIP extract')
    order = ['CIA', '3DSX', 'FIRM', 'Luma title patch', 'ZIP extract']
    return ', '.join(x for x in order if x in kinds) or 'download'


def main():
    apps = bs.build_apps()
    buckets = {g: [] for g in GROUP_ORDER}
    for e in apps:
        buckets[classify(e['info']['title'])].append(e)

    md = ['## Included applications (%d)' % len(apps), '']
    md.append(
        '%d verified homebrew apps: a curated core plus 74 community '
        'discoveries sourced straight from each project\'s GitHub releases. '
        'The full table with every source repository lives in '
        '[APPS_LIST.md](APPS_LIST.md).' % len(apps))
    md.append('')
    for g in GROUP_ORDER:
        es = buckets.get(g, [])
        if not es:
            continue
        md.append('### ' + g)
        md.append('')
        md.append('| App | Author | Version | Install options |')
        md.append('|-----|--------|---------|-----------------|')
        for e in sorted(es, key=lambda x: x['info']['title'].lower()):
            i = e['info']
            md.append('| %s | %s | %s | %s |' % (
                i['title'], i['author'], i['version'], describe(e)))
        md.append('')
    md.append('*(%s apps total — the store lists each one exactly once.)*' % len(apps))
    md.append('')
    md.append('### What each format means')
    md.append('')
    md.append('- **CIA** — installed to the HOME menu (requires CFW)')
    md.append('- **3DSX** — copied to `/3ds/` for the Homebrew Launcher')
    md.append("- **FIRM** — firmware payload, copied into `/luma/payloads/` for "
              "Luma's chainloader")
    md.append('- **Luma title patch** — ROM-hack style overlay written into '
              '`/luma/titles/`')
    md.append('- **ZIP extract** — extracted from a downloaded zip archive; '
              'paths are shown inside Universal-Updater')
    new_md = '\n'.join(md) + '\n'

    readme = os.path.join(ROOT, 'README.md')
    s = io.open(readme, encoding='utf8', newline='').read()
    m = re.search(r'## Included applications \(\d+\)', s)
    if not m:
        sys.exit('section not found')
    start = m.start()
    tail = s.index('\n## Store URLs')
    s = s[:start] + new_md + s[tail:]
    io.open(readme, 'w', encoding='utf8', newline='').write(s)
    print('README.md updated with %d apps' % len(apps))


if __name__ == '__main__':
    main()
