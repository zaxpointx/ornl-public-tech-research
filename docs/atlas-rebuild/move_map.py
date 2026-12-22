#!/usr/bin/env python3
"""Build and check the move map for the four-atlas split. Read-only on every source repo.

build   write files.csv (every tracked file) and entries.csv (every known project, tool and guide entry)
check   fail if the tables differ from these rules, or the rules lose, double-book or collide anything
after   once files have moved: fail if a file, entry or pointer is missing, or a moved page lost text

Projects named only inside unmerged reports come from report-projects.csv, which is edited by hand.
A check can prove nothing is unaccounted for. Whether each home is right still needs a person.
"""
import csv, hashlib, io, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECTS = HERE.parents[2]
ORNL, CYBER, GUIDES = 'ornl-public-tech-research', 'cyber-learning-atlas', 'research-guides'
LABS, SE, SEARCH = 'national-labs-atlas', 'software-engineering-atlas', 'atlas-search'
# Pinned so the map keeps meaning the same files after branches move on.
PINS = [  # repo, name, commit, base (only files changed since base), or None for the whole tree
    (ORNL, 'main', '401a4b8e430e55053db7875d2e221c56adb20a33', None),
    (CYBER, 'PR 20', '1d33501', None),
    (CYBER, 'expand/sources-and-project-studies', '1ed70bd', '3cfaca4'),
    (CYBER, 'research/discovery', 'a594d13', '3cfaca4'),
    (CYBER, 'research/government', '7a5f796', '3cfaca4'),
    (CYBER, 'research/national-labs', 'e73b431', '3cfaca4'),
    (CYBER, 'research/researchers', 'b2fb9aa', '3cfaca4'),
    (CYBER, 'research/universities', 'd1346bb', '3cfaca4'),
    (GUIDES, 'main', '59000dd', None),
]
UNTRACKED = [(GUIDES, 'untracked', 'README.md')]
FILE_COLS = ['source_repo', 'source', 'commit', 'old_path', 'action', 'new_repo', 'new_path', 'pointer', 'note']
ENTRY_COLS = ['id', 'title', 'found_in', 'action', 'home', 'same_as', 'basis', 'note']
ATLASES = {ORNL, LABS, CYBER, SE}
GONE = {'retire', 'merge', 'split'}  # these need a note; entries and EXTRA cover where the content goes
# Pages whose content lands in more than one place.
EXTRA = {'library/FIELD-GUIDE-2026.md': [(SE, 'guides/building-software-in-2026.md'), (CYBER, 'guides/securing-software-in-2026.md')]}

# Moved files that had to change to work in their new home, and why. Everything else must match its original.
CHANGED = {
    'scripts/guide_library.py': 'searches four sibling atlases instead of this repo; adds source, date and evidence to results',
    'tests/test_guide_library.py': 'fixture follows the new layout; two tests added',
    'library/eval.json': 'page names in the expected answers follow the split; no question changed',
    'library/README.md': 'rewritten as the front page of the search repo; original text kept in docs/bookshelf-2026-12-21.md',
    'software-engineering/README.md': 'front page rewritten for the new repo; lab projects now link out',
    'atlas/y12/learn-and-build.md': 'personal details removed',
    'atlas/y12/briefs/bernie-ai-pilot.md': 'fact-check fix',
    'research-findings/researchers.md': 'names replaced by roles, per Cyber Atlas rule 4',
    'guides/famous-hacks-case-studies/README.md': 'names replaced by roles, per Cyber Atlas rule 4',
    'guides/famous-hacks-case-studies/sources.md': 'names replaced by roles, per Cyber Atlas rule 4',
    'atlas/y12/README.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/briefs/digital-twin-llm-maintenance.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/briefs/embos.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/briefs/licensable-software-portfolio.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/briefs/noc-soc.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/briefs/rcapts.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/briefs/task-load-training-patent.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/deep-dives/cyber-program-from-the-outside.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/deep-dives/software-and-digital-transformation.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/signals.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/source-ledger.md': 'fact-check corrections, 2026-12-22',
    'atlas/y12/verification.md': 'fact-check corrections, 2026-12-22',
    'discovery/scouting/2026-11-22-y12-scout.md': 'fact-check corrections, 2026-12-22',
    'guides/agent-architecture-teardown/README.md': 'fact-check corrections, 2026-12-22',
    'guides/national-labs-field-guide/README.md': 'fact-check corrections, 2026-12-22',
    'guides/unsolved-problems-map/README.md': 'fact-check corrections, 2026-12-22',
    'library/guides.json': 'fact-check corrections, 2026-12-22',
    'projects/cisa-presidents-cup.md': 'fact-check corrections, 2026-12-22',
    'projects/inl-icsnpp.md': 'fact-check corrections, 2026-12-22',
    'projects/llnl-surfactant.md': 'fact-check corrections, 2026-12-22',
    'research-findings/discovery.md': 'fact-check corrections, 2026-12-22',
    'research-findings/government.md': 'fact-check corrections, 2026-12-22',
    'research-findings/national-labs.md': 'fact-check corrections, 2026-12-22',
    'research-findings/universities.md': 'fact-check corrections, 2026-12-22',
}
# entries whose id changed after the move: old id -> id in the new index
RENAMED = {'buggy-program-program': 'inl-buggy-program-program'}


def git(repo, *args):
    return subprocess.run(['git', '-C', str(PROJECTS / repo), *args], check=True, capture_output=True, text=True).stdout


def listing(repo, commit, base):
    if base:
        return git(repo, 'diff', '--name-only', base, commit).split('\n')[:-1]
    return git(repo, 'ls-tree', '-r', '--name-only', commit).split('\n')[:-1]


# ---- files: first matching rule wins -------------------------------------------------
# (pattern, action, new repo, new path with \1 groups, leave a pointer at the old path, note)
RULES = {
    (ORNL, 'main'): [
        (r'.*\.pyc', 'retire', '', '', 'no', 'compiled cache committed by accident'),
        (r'atlas/y12/(.*)', 'move', LABS, r'y12/\1', 'pages', 'Y-12 is not ORNL'),
        (r'discovery/scouting/2026-11-22-y12-scout\.md', 'move', LABS, 'y12/scouting/2026-11-22-y12-scout.md', 'no', ''),
        (r'library/HIDDEN-PROJECTS\.md', 'split', LABS, '', 'yes', 'one card per project; homes are in entries.csv'),
        (r'library/FIELD-GUIDE-2026\.md', 'split', SE, '', 'yes', 'building sections go to software engineering; security sections go to cyber'),
        (r'library/GAPS\.md', 'move', SEARCH, 'docs/gaps-2026-12-21.md', 'yes', 'kept as a dated audit; open items carried into ATLAS-REBUILD.md'),
        (r'library/(.*)', 'move', SEARCH, r'library/\1', 'README only', ''),
        (r'scripts/guide_library\.py', 'move', SEARCH, 'scripts/guide_library.py', 'no', 'repo roots must become the four atlases'),
        (r'tests/test_guide_library\.py', 'move', SEARCH, 'tests/test_guide_library.py', 'no', ''),
        (r'(.*)', 'keep', ORNL, r'\1', 'no', ''),
    ],
    (CYBER, 'PR 20'): [
        (r'projects/ics-and-grid\.md', 'split', LABS, '', 'no', 'all three entries were INL projects, so the page moved whole; projects/README.md links to them'),
        (r'software-engineering/README\.md', 'move', SE, 'README.md', 'yes', 'becomes the new front page'),
        (r'software-engineering/(.*)', 'split', SE, '', 'no', 'entries stay on the same page unless entries.csv sends them to another atlas'),
        (r'(.*)', 'keep', CYBER, r'\1', 'no', ''),
    ],
    (CYBER, 'expand/sources-and-project-studies'): [
        (r'projects/(inl-malcolm|inl-icsnpp|llnl-surfactant)\.md', 'move', LABS, r'cards/\1.md', 'no', 'never reached main, so no public link breaks'),
        (r'projects/README\.md', 'merge', CYBER, '', 'no', 'combine with the PR 20 version by hand'),
        (r'projects/(.*)', 'move', CYBER, r'cards/\1', 'no', 'own folder, because the two branches check projects/ pages against different formats'),
        (r'(studies|sources)/(.*)', 'keep', CYBER, r'\1/\2', 'no', 'new pages'),
        (r'(.*)', 'merge', CYBER, '', 'no', 'edits a file that main or PR 20 also has; combine by hand'),
    ],
    (CYBER, 'research/national-labs'): [(r'.*', 'move', LABS, 'research/cyber-projects-2026-11-22.md', 'no', 'never reached main')],
    (GUIDES, 'main'): [
        (r'guides/(national-labs-field-guide|user-facility-atlas|unsolved-problems-map)/(.*)', 'move', LABS, r'guides/\1/\2', 'no', 'PRIVATE today; needs approval to publish'),
        (r'guides/famous-hacks-case-studies/(.*)', 'move', CYBER, r'case-studies/\1', 'no', 'PRIVATE today; needs approval to publish; overlaps incidents/, link rather than copy'),
        (r'guides/agent-architecture-teardown/(.*)', 'move', SE, r'guides/agent-architecture-teardown/\1', 'no', 'PRIVATE today; needs approval to publish'),
        (r'(.*)', 'keep', GUIDES, r'\1', 'no', 'repo stays private as the original copy'),
    ],
    (GUIDES, 'untracked'): [(r'(.*)', 'keep', GUIDES, r'\1', 'no', 'not committed yet; Cayden should commit it')],
}
for topic in ('discovery', 'government', 'researchers', 'universities'):
    RULES[CYBER, f'research/{topic}'] = [(r'.*', 'move', CYBER, f'research/findings/{topic}.md', 'no', 'never reached main')]


def files():
    found = [(r, n, c, p) for r, n, c, b in PINS for p in listing(r, c, b)] + [(r, n, '', p) for r, n, p in UNTRACKED]
    for repo, name, commit, path in found:
        for pattern, action, new_repo, new_path, pointer, note in RULES[repo, name]:
            hit = re.fullmatch(pattern, path)
            if hit:
                target = hit.expand(new_path)
                if pointer == 'README only':
                    pointer = 'yes' if path.endswith('/README.md') else 'no'
                elif pointer == 'pages':
                    pointer = 'yes' if path.endswith('.md') else 'no'
                yield dict(zip(FILE_COLS, (repo, name, commit[:7], path, action, new_repo, target, pointer, note)))
                break


# ---- entries --------------------------------------------------------------------------
# First match wins. 1: ORNL is the first-named maker, or it is already in an ORNL catalog -> ORNL.
# 2: the first-named maker is another DOE lab, Y-12 or a DOE-wide program -> national labs.
# 3: security -> cyber. 4: the rest -> software engineering.
# Guides, courses, competitions and source lists follow their topic; a list about the labs themselves goes to national labs.
# Cyber Atlas tool-* entries teach how to use a tool, so they count as guides.
LAB_MADE = {
    'se-kokkos': 'Sandia', 'se-mfem': 'LLNL', 'se-petsc': 'Argonne', 'se-trilinos': 'Sandia', 'se-charliecloud': 'LANL',
    'se-e4s': 'DOE-wide', 'se-spack': 'LLNL', 'se-flux': 'LLNL', 'se-gridlabd': 'PNNL', 'se-amrex': 'LBNL', 'se-moose': 'INL',
    'se-e3sm-scream': 'DOE-wide', 'se-epics': 'LANL, then Argonne', 'proj-cisa-thorium': 'Sandia with CISA',
    'proj-inl-cie': 'INL', 'proj-inl-cyote': 'INL', 'proj-inl-malcolm': 'INL', 'proj-sandia-emulytics': 'Sandia',
    'proj-pnnl-shadow-figment': 'PNNL', 'project-llnl-surfactant': 'LLNL', 'project-inl-icsnpp': 'INL',
    'project-sandia-firewheel': 'Sandia', 'project-sandia-bennu': 'Sandia', 'source-lab-github-orgs': 'list about the labs',
    'source-osti-doecode': 'list about the labs',
}
ORNL_MADE = {'se-adios2': 'ORNL catalog', 'se-olcf-frontier-docs': 'ORNL catalog'}
SECURITY = {'se-chromium-site-isolation'}  # filed under software engineering, but the subject is security
SAME = {  # duplicate -> the entry that survives; anything unique is merged into it first
    'project-inl-malcolm': 'proj-inl-malcolm', 'project-cisa-thorium': 'proj-cisa-thorium', 'project-aixcc-buttercup': 'proj-buttercup-crs',
    'project-re-stack': 'proj-ghidra', 'source-nsa-codebreaker': 'proj-nsa-codebreaker', 'source-aixcc': 'proj-darpa-aixcc',
    'source-inl-cie': 'proj-inl-cie', 'project-sandia-firewheel': 'proj-sandia-emulytics',
    'se-adios2': 'ornl:adios2', 'se-olcf-frontier-docs': 'ornl:olcf-user-docs', 'hidden-photon': 'ornl:photon',
    'lead:nv': 'ornl:nessus-visualization', 'lead:vehicle-attack-analysis-framework': 'ornl:vaaf',
    'lead:d2u-user-emulator': 'ornl:data-driven-user-emulator',
    'lead:orca-avd': 'ornl:orca', 'lead:ai-atac-cyber-range': 'ornl:ai-ml-cyber-range',
}
NOTES = {  # why a home is provisional, or what the merge must not lose
    'se-sel4': 'kept apart from proj-hacms-sel4 on purpose: this studies the kernel, that one studies the DARPA program',
    'project-re-stack': 'bundles three tools: OGhidra and Kaiju have their own rows',
    'tool-zeek': 'usage guide for a tool that is independent today; it began at LBNL as Bro in 1995, so link it from national labs',
    'project-cisa-decider': 'bundles two tools: Playbook-NG has its own row',
}
HIDDEN = [  # library/HIDDEN-PROJECTS.md has no ids, so they are assigned here: id, heading text, home, basis
    ('hidden-photon', 'Photon, Oak Ridge', ORNL, 'ORNL'), ('hidden-aloha', 'ALOHA, Pacific Northwest', LABS, 'PNNL'),
    ('hidden-hades', 'HADES, Sandia', LABS, 'Sandia'), ('hidden-neutron-proof', 'A zero-knowledge proof made of neutrons', CYBER, 'Princeton first, PPPL second'),
    ('hidden-trilab-model', 'One AI model across three weapons labs', LABS, 'Sandia, LANL, LLNL'), ('hidden-osprey', 'Osprey, Berkeley Lab', LABS, 'LBNL'),
    ('hidden-xray-scientist', 'The AI X-ray scientist', LABS, 'SLAC'), ('hidden-mada', 'MADA, Livermore', LABS, 'LLNL'),
    ('hidden-ursa', 'URSA, Los Alamos', LABS, 'LANL'), ('hidden-hls4ml', 'An AI that decides in 50 billionths of a second', LABS, 'Fermilab first on the hls4ml paper; the result itself is from CMS at CERN'),
    ('hidden-neuromorphic', 'Brain-like chips that do hard math', LABS, 'Sandia'), ('hidden-stat', 'Finding one stuck program among a million', LABS, 'LLNL'),
    ('hidden-gufi', "Searching a supercomputer's files with tiny databases", LABS, 'LANL'),
    ('hidden-scot', 'SCOT, Sandia', LABS, 'Sandia'), ('hidden-wintap', 'Wintap, Livermore', LABS, 'LLNL'),
]
HOMES = {'ornl': ORNL, 'labs': LABS, 'cyber': CYBER, 'se': SE}


def table(repo, commit, path):
    return list(csv.DictReader(io.StringIO(git(repo, 'show', f'{commit}:{path}'))))


def entries():
    main = PINS[0][2]
    for path in ('discovery/catalog.csv', 'atlas/cyber/cyber-catalog.csv'):
        for row in table(ORNL, main, path):
            yield make('ornl:' + row['id'], row['name'], f'{ORNL}: {path}', ORNL, 'ORNL catalog')
    for row in table(ORNL, main, 'atlas/y12/y12-catalog.csv'):
        yield make('y12:' + row['id'], row['name'], f'{ORNL}: atlas/y12/y12-catalog.csv', LABS, 'Y-12')
    known = {row['id'] for path in ('discovery/catalog.csv', 'atlas/cyber/cyber-catalog.csv') for row in table(ORNL, main, path)}
    for row in table(ORNL, main, 'discovery/leads.csv'):
        same = 'ornl:' + row['id'] if row['id'] in known else SAME.get('lead:' + row['id'], '')
        yield make('lead:' + row['id'], row['name'], f'{ORNL}: discovery/leads.csv', ORNL, f'ORNL lead, {row["status"]}', same)
    old = table(CYBER, '1d33501', 'index/entries.csv')
    ids = {r['id'] for r in old}
    found = [(r, 'PR 20') for r in old] + [(r, 'expand branch') for r in table(CYBER, '1ed70bd', 'index/entries.csv') if r['id'] not in ids]
    for row, where in found:
        # A duplicate goes wherever the entry that survives goes.
        key = SAME[row['id']] if SAME.get(row['id']) in LAB_MADE else row['id']
        if key in ORNL_MADE:
            home, basis = ORNL, ORNL_MADE[key]
        elif key in LAB_MADE:
            home, basis = LABS, LAB_MADE[key]
        elif key.startswith('se-') and key not in SECURITY:
            home, basis = SE, 'software engineering topic'
        else:
            home, basis = CYBER, 'security topic'
        yield make(row['id'], row['title'], f'{CYBER} {where}: {row["path"]}', home, basis)
    text = git(ORNL, 'show', main + ':library/HIDDEN-PROJECTS.md')
    for key, title, home, basis in HIDDEN:
        if title not in text:
            raise SystemExit(f'{key}: heading not found in HIDDEN-PROJECTS.md')
        yield make(key, title, f'{ORNL}: library/HIDDEN-PROJECTS.md', home, basis)
    for row in read('report-projects.csv'):
        yield make(row['id'], row['name'], f'{CYBER} {row["source"]}', HOMES[row['home']], row['maker'], row['same_as'], row['note'])


def make(key, title, where, home, basis, same='', note=''):
    same = same or SAME.get(key, '')
    action = 'merge into same_as' if same else 'keep' if re.match(re.escape(home) + '[ :]', where) else 'move'
    return dict(zip(ENTRY_COLS, (key, title, where, action, home, same, basis, note or NOTES.get(key, ''))))


def write(name, cols, rows):
    with (HERE / name).open('w', newline='', encoding='utf-8') as handle:
        out = csv.DictWriter(handle, cols, lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def read(name):
    with (HERE / name).open(newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


def problems(rows, items):
    """Everything wrong with the rules themselves, whatever the CSVs say."""
    bad = []
    want = Counter((r, n, p) for r, n, c, b in PINS for p in listing(r, c, b)) + Counter(UNTRACKED)
    have = Counter((r['source_repo'], r['source'], r['old_path']) for r in rows)
    bad += [f'file not mapped: {k}' for k in want - have] + [f'file mapped twice or unknown: {k}' for k in have - want]
    lands = defaultdict(list)
    for r in rows:
        if r['action'] in GONE and not r['note']:
            bad.append(f'{r["old_path"]}: {r["action"]} needs a note')
        if r['action'] == 'retire' and not r['old_path'].endswith('.pyc'):
            bad.append(f'{r["old_path"]}: only compiled caches may be retired')
        if r['action'] != 'retire' and not r['new_repo'] or r['action'] not in GONE and not r['new_path']:
            bad.append(f'{r["old_path"]}: no destination')
        if r['new_path']:  # Mac disks treat README.md and readme.md as one file
            lands[r['new_repo'], r['new_path'].lower()].append(r['old_path'])
    for path, places in EXTRA.items():
        for repo, new in places:
            lands[repo, new.lower()].append(path)
    bad += [f'two files land on {k}: {v}' for k, v in lands.items() if len(v) > 1]
    ids = Counter(r['id'] for r in items)
    bad += [f'entry listed twice: {k}' for k, n in ids.items() if n > 1]
    by_id = {r['id']: r for r in items}
    for r in items:
        if r['home'] not in ATLASES:
            bad.append(f'{r["id"]}: unknown home {r["home"]!r}')
        if r['same_as']:
            kept = by_id.get(r['same_as'])
            if not kept:
                bad.append(f'{r["id"]}: duplicate of unknown entry {r["same_as"]}')
            elif kept['same_as']:
                bad.append(f'{r["id"]}: points at {r["same_as"]}, which is itself a duplicate')
            elif kept['home'] != r['home']:
                bad.append(f'{r["id"]}: duplicate of {r["same_as"]} but the homes differ')
    bad += [f'rule names an unknown entry: {k}' for k in (*LAB_MADE, *ORNL_MADE, *SECURITY, *SAME, *NOTES) if k not in by_id]
    return bad


def check():
    rows, items = list(files()), list(entries())
    bad = problems(rows, items)
    bad += [f'{name} differs from the rules; run build' for name, fresh in (('files.csv', rows), ('entries.csv', items)) if read(name) != fresh]
    print('\n'.join(bad) or f'move map ok: {len(rows)} files, {len(items)} entries, {sum(not r["same_as"] for r in items)} after merging duplicates')
    return bool(bad)


def lines(text):
    """Prose lines with link targets and spacing removed, so a repaired link is not counted as lost text."""
    clean = re.sub(r'\]\([^)]*\)|https?://\S+', '', text)
    return {re.sub(r'\W+', ' ', line).strip().lower() for line in clean.splitlines() if len(line.split()) > 3}


def after():
    bad, corpus = [], {}
    for r in read('files.csv'):
        repo, new = r['new_repo'], r['new_path']
        for repo, new in EXTRA.get(r['old_path'], [(repo, new)] if new else []):
            if not (PROJECTS / repo / new).is_file():
                bad.append(f'missing: {repo}/{new}')
        if r['action'] == 'move' and r['commit'] and r['old_path'] not in CHANGED and (PROJECTS / repo / new).is_file():
            old = subprocess.run(['git', '-C', str(PROJECTS / r['source_repo']), 'show', f'{r["commit"]}:{r["old_path"]}'], check=True, capture_output=True).stdout
            now = (PROJECTS / repo / new).read_bytes()
            if new.endswith('.md'):
                lost = lines(old.decode()) - lines(now.decode())
                if lost:
                    bad.append(f'{repo}/{new}: {len(lost)} lines changed or lost, e.g. {sorted(lost)[0][:80]!r}')
            elif hashlib.sha256(old).digest() != hashlib.sha256(now).digest():
                bad.append(f'{repo}/{new}: differs from the original')
        if r['pointer'] == 'yes':
            stub = PROJECTS / r['source_repo'] / r['old_path']
            if not stub.is_file() or repo not in stub.read_text(encoding='utf-8'):
                bad.append(f'no pointer at {r["source_repo"]}/{r["old_path"]}')
    for r in read('entries.csv'):
        if not r['same_as']:
            home = r['home']
            if home not in corpus:
                corpus[home] = '\n'.join(p.read_text(encoding='utf-8') for p in (PROJECTS / home).rglob('*.csv')
                                         if '.git' not in p.parts and '.cache' not in p.parts and 'atlas-rebuild' not in p.parts)
            entry = r['id'].split(':')[-1]
            if not re.search(r'(?m)^"?' + re.escape(RENAMED.get(entry, entry)) + '"?,', corpus[home]):
                bad.append(f'{r["id"]}: not in any index or catalog in {home}')
    print('\n'.join(bad) or 'every file, entry and pointer is in place')
    return bool(bad)


if __name__ == '__main__':
    command = sys.argv[1] if len(sys.argv) == 2 else ''
    if command == 'build':
        write('files.csv', FILE_COLS, files())
        write('entries.csv', ENTRY_COLS, entries())
    elif command not in ('check', 'after'):
        raise SystemExit(__doc__)
    sys.exit({'build': check, 'check': check, 'after': after}[command]())
