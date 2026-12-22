"""Draw random sourced claims from the four atlases for a fresh checker.

A claim is one line of a page that carries a [KNOWN] or [CORROBORATED] label and an outside link,
in the line itself or in the nearest "Sources" line of the same section. Logs, archives and raw
output are left out. 25 claims come from each atlas, spread over pages.

    python3 docs/atlas-rebuild/sample_claims.py SEED > claims.json
"""
import json
import random
import re
import sys
from pathlib import Path

PROJECTS = Path(__file__).resolve().parents[3]
ATLASES = {'ornl': 'ornl-public-tech-research', 'labs': 'national-labs-atlas',
           'cyber': 'cyber-learning-atlas', 'software': 'software-engineering-atlas'}
SKIP = re.compile(r'(^|/)(\.|verification|batches|raw|archive|scripts|tests|docs/atlas-rebuild|docs/portfolio-expansion|docs/evidence)')
LABEL = re.compile(r'\b(KNOWN|CORROBORATED)\b')
LINK = re.compile(r'https?://[^\s)>\]|"]+')


def claims(root):
    for path in sorted(root.rglob('*.md')):
        name = path.relative_to(root).as_posix()
        if SKIP.search(name) or name in ('AGENTS.md', 'CLAUDE.md', 'RULES.md'):
            continue
        for section in re.split(r'(?m)^(?=#{1,4} )', path.read_text(encoding='utf-8')):
            nearby = [u for line in section.splitlines() if re.search(r'\bSources?\b', line) for u in LINK.findall(line)]
            heading = section.splitlines()[0] if section.strip() else ''
            for line in section.splitlines():
                body = re.sub(r'\[(KNOWN|CORROBORATED)[^\]]*\]', '', line)
                if not LABEL.search(line) or len(re.findall(r'[A-Za-z]{3,}', body)) < 8 or 'means' in line and '`[KNOWN]`' in line:
                    continue
                links = LINK.findall(line) or nearby
                if links:
                    yield {'page': name, 'heading': heading.strip('# '), 'claim': line.strip(), 'section': section.strip()[:1500], 'links': links[:6]}


def main(seed):
    pick = random.Random(seed)
    out = []
    for atlas, folder in ATLASES.items():
        pages = {}
        for claim in claims(PROJECTS / folder):
            pages.setdefault(claim['page'], []).append(claim)
        pool = sum(len(v) for v in pages.values())
        print(f'{atlas}: {pool} claims on {len(pages)} pages', file=sys.stderr)
        # Every claim is equally likely, except that one page can supply at most four of the 25.
        order = [c for v in pages.values() for c in v]
        pick.shuffle(order)
        used, chosen = {}, []
        for claim in order:
            if used.get(claim['page'], 0) < 4:
                used[claim['page']] = used.get(claim['page'], 0) + 1
                chosen.append(claim)
            if len(chosen) == 25:
                break
        out += [dict(id=f'{atlas}-{i}', atlas=atlas, repo=folder, **c) for i, c in enumerate(chosen, 1)]
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main(sys.argv[1])
