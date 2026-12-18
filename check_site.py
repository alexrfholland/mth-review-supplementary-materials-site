"""Check the rendered release with Python's standard library."""
from csv import DictReader
from html.parser import HTMLParser
from pathlib import Path
import re
import json
from hashlib import sha256
from urllib.parse import unquote, urlsplit

for filename, expected in json.loads(Path('appendices/_tables/manifest.json').read_text()).items():
    assert sha256(Path(filename).read_bytes()).hexdigest() == expected, f"Rebuild Great Tables with tables.py for {filename}"
root = Path('_site').resolve()
counts = {'agents': 18, 'styles': 59, 'seeds': 394, 'seed-bibliography': 111, 'additional-references': 887, 'pairs': 429, 'earlier-ranks': 90,
          'clusters': 61, 's1': 18, 's2': 93, 's3': 2}
page_counts = {**counts, 'seeds': counts['seed-bibliography'], 'policy': 61}
page_counts.pop('seed-bibliography')
pages = {'index.html','live.html','agent-styles.html','style-trends.html'} | {'appendices/' + k + '.html' for k in (*page_counts, 'flow', 'scales', 'protocol', 'coding', 'corpus', 'network', 'mapping', 'scoring', 'patterns', 'lift', 'flows')}
apps = {'interactive/agent-styles.html','interactive/style-trends.html'}
assert pages | apps == {p.relative_to(root).as_posix() for p in root.rglob('*.html')}
for filename, expected in json.loads(Path('interactive/manifest.json').read_text()).items():
    assert sha256(Path(filename).read_bytes()).hexdigest() == expected, f"Rebuild the interactive data with interactive.py for {filename}"
    if filename.startswith('interactive/'):
        assert (root / filename).read_bytes() == Path(filename).read_bytes(), filename
app = json.loads((root / 'interactive/agent-styles.json').read_text(encoding='utf-8'))
assert len(app['kinds']) == 18 and len(app['data']) == 20 and len(app['grp']) == 59, 'interactive data'
assert sum(x[5] >= 1.5 and x[3] >= 10 for v in app['data']['atlas|none'].values() for x in v) == 293
assert {x.stem for x in root.rglob('*.csv')} == set(counts)
data = {}
for name, expected in counts.items():
    path = root / 'data' / (name + '.csv')
    assert path.read_bytes() == (Path('data') / path.name).read_bytes()
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(DictReader(f))
    assert len(rows) == expected and all(None not in row and None not in row.values() for row in rows), name
    data[name] = rows

for k in ('agents','styles'):
    assert all(all(r[field] for field in ('definition','form_2','form_3')) for r in data[k])
assert len({r['family'] for r in data['styles']}) == 11
assert sum(int(r['works']) for r in data['clusters']) == 31399
assert sum(int(r['route']) for r in data['clusters']) == 2890
assert sum(bool(r['search']) for r in data['seeds']) == 329
assert sum(bool(r['cluster']) for r in data['seeds']) == 305
assert sum(r['comparison'] == 'Design' for r in data['seeds']) == 31
assert sum(r['comparison'] == 'Agency' for r in data['seeds']) == 141
# Each source has one row, even when it contributes to both taxonomies.
seeds = {'Design': 'design seed', 'Agent': 'agent taxonomy', 'Style': 'decision-style taxonomy'}
bib = data['seed-bibliography']
assert all(all(r[k] for k in ('authors','attribution','year','title','publication','classification')) for r in bib)
assert len({r['title'] for r in bib}) == len(bib)
register = {unquote(r['doi']).lower() or r['citation']: r['comparison'] for r in data['seeds']}
groups = {key: set() for key in seeds}
for r in bib:
    work = r['doi'].lower()
    if work not in register:
        work = r['attribution'].removesuffix(' (eds)') + ', ' + r['year']
    badges = r['classification'].split('; ')
    assert set(badges) <= set(seeds.values()) and len(badges) == len(set(badges))
    for key, label in seeds.items():
        if label in badges:
            assert register[work] == ('Design' if key == 'Design' else 'Agency'), work
            groups[key].add(work)
assert {key:len(v) for key,v in groups.items()} == {'Design':31, 'Agent':47, 'Style':36}
assert len(groups['Agent'] | groups['Style']) == 80
assert len(groups['Agent'] & groups['Style']) == 3
# Reconcile the number added to the search and the shared seed labels.
refs = data['additional-references']
assert list(refs[0]) == list(bib[0])
assert len({r['title'] for r in refs}) == len(refs)
assert len({r['doi'] for r in refs if r['doi']}) == sum(bool(r['doi']) for r in refs) == 870
routes = {'Zotero': 'Zotero', 'Snowball': 'Atlas via seed snowballing'}
roots = {unquote(r['doi']).lower() for r in data['seeds'] if r['search'] and r['doi']}
snowballed = set()
seed_labels = {r['doi'].lower(): r['classification'] for r in bib if r['doi']}
for r in refs:
    assert all(r[k] for k in ('authors','attribution','year','title','publication','classification'))
    assert r['year'].isdigit() and (unquote(r['url']) == 'https://doi.org/' + r['doi'] if r['doi'] else not r['url'])
    badges = r['classification'].split('; ')
    assert badges.pop(0) == routes['Zotero']
    if badges and badges[0] == routes['Snowball']:
        assert r['doi']
        snowballed.add(r['doi'])
        badges.pop(0)
    assert '; '.join(badges) == seed_labels.get(r['doi'], '')
assert len(snowballed) == 353
assert len({r['doi'] for r in refs} & roots - snowballed) == 6
assert sum(r['doi'] not in roots | snowballed for r in refs) == 528
assert sum(r['doi'] in seed_labels for r in refs) == 5
pairs = data['pairs']
assert len({(r['kind'],r['style']) for r in pairs}) == len(pairs)
assert sum(r['atlas']=='Pass' for r in pairs) == 381
assert sum(r['design']=='Pass' for r in pairs) == 26
assert len([r for r in pairs if r['rank'] and int(r['rank']) <= 5]) == 90
assert {r['kind'] for r in pairs} == {r['name'] for r in data['agents']}
assert {r['style'] for r in pairs} <= {r['name'] for r in data['styles']}
assert not any(r['kind']=='Animals as single organisms' and r['style']=='Formal analysis' for r in pairs)
assert [r['time'] for r in pairs if r['kind']=='Families and social groups' and r['style']=='Voting and averaging'] == ['Middle']
assert all(r['complexity'] in {'Simple','Anticipatory','Representational'} for r in pairs)

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()
        self.n = 0
        self.tbody = False

    def handle_starttag(self, tag, items):
        attrs = dict(items)
        if tag == 'tbody':
            self.tbody = True
        if tag == 'tr' and self.tbody:
            self.n += 1
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        for attr in ('href','src'):
            if attrs.get(attr):
                self.refs.append(attrs[attr])

    def handle_endtag(self, tag):
        if tag == 'tbody':
            self.tbody = False

docs = {}
for page in sorted(pages):
    path = root / page
    doc = docs[path] = Links()
    html = path.read_text(encoding='utf-8')
    assert 'Work in progress' in html and 'filter.js' in html
    assert '{{< include' not in html and 'seed-register.html' not in html
    doc.feed(html)
    if path.stem in page_counts:
        assert doc.n == page_counts[path.stem], (path.name,doc.n)
    if path.stem == 'additional-references':
        for key, label in {**routes, **seeds}.items():
            total = sum(label in r['classification'].split('; ') for r in refs)
            assert html.count(f'<span class="pill" data-badge="{key}">{label}</span>') == total
        assert all(r['url'] in doc.refs for r in refs if r['url'])
        assert 'additional-references.csv' in html
    if path.stem == 'seeds':
        # The article cites the design and agency views separately as S4 and S5.
        tags = [set(value.split()) for value in re.findall(r'<tr data-comparison="([^"]+)"', html)]
        assert len(tags) == len(bib)
        assert all(('Agency' in row) == bool({'Agent', 'Style'} & row) for row in tags)
        for number, sample, expected in [('S4', 'Design', 31), ('S5', 'Agency', 80)]:
            assert f'<option value="{sample}">{number} · {sample} seed</option>' in html
            assert sum(sample in row for row in tags) == expected
        for key, label in seeds.items():
            assert html.count(f'<span class="pill" data-badge="{key}">{label}</span>') == len(groups[key])
        assert all(r['url'] in doc.refs for r in bib if r['url'])
        assert 'seed-bibliography.csv' in html and 'Search outcome' not in html
for path in [*docs, *(root / p for p in apps), *root.rglob('*.csv'), root / 'search.json']:
    assert not re.search(r'file:/{2}|/(?:Users|home)/[\w.~-]+/|_scratch/|zotero://|\.sqlite\b|\bTODO\b',path.read_text(encoding='utf-8'),re.I), path
for path, doc in docs.items():
    for link in doc.refs:
        url = urlsplit(link)
        if url.netloc or url.scheme:
            assert url.scheme in ('https','http','data','mailto'), (path,link)
            continue
        dest = (path.parent / unquote(url.path)).resolve() if url.path else path
        if dest.is_dir():
            dest = dest / 'index.html'
        assert root in dest.parents and dest.is_file(), (path,link)
        if dest in docs and url.fragment and not url.fragment.startswith('tabset-'):
            assert unquote(url.fragment) in docs[dest].ids, (path,link)
print(f'Validated {len(pages)} pages, {len(data)} datasets, internal links, row counts and release totals.')
