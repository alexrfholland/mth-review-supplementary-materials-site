"""Render the public CSV snapshots as searchable, progressively enhanced Quarto tables."""
import csv
from hashlib import sha256
import json
import re
from html import escape as esc
from pathlib import Path
from urllib.parse import urlencode

out = Path("appendices/_tables")
out.mkdir(exist_ok=True)


def read(name):
    with open(f"data/{name}.csv", encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def rich(value):
    # Only turn explicit HTTPS citations and emphasis into HTML.
    value = esc(value).replace(r"\*", "✳")
    value = re.sub(r"\[([^\]]+)\]\((https?://[^\s]+?)\)(?=[\s),.;]|$)", r'<a href="\2">\1</a>', value)
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", value).replace("✳", "<sup>∗</sup>")


def link(page, text, **params):
    return f'<a href="{page}.html?{esc(urlencode(params))}">{esc(text)}</a>'


def entry(title, detail):
    return f'<div class="line"><b>{esc(title)}</b> {detail}</div>' if detail else ''


def sub(value):
    return f'<span class="meta">{value}</span>' if value else ''


def strong(text):
    return f'<strong>{esc(text)}</strong>'


def cluster(c):
    return link('clusters', 'Cluster ' + c, id=c) if c else ''


def table(name, headers, filters, render, label, rows=None):
    """Render the review's Great Tables as Quarto fragments."""
    from great_tables import GT
    import pandas as pd
    filename = "clusters" if name == "policy" else name
    records = read(name) if rows is None else rows
    if name == 'seed-bibliography':
        body = [
            '<section class="catalogue bibliography" aria-label="Seed bibliography">',
            '<div class="seed-tools"><form class="filters" hidden>',
            '<input name="find" type="search" aria-label="Search the bibliography" placeholder="Search the bibliography">',
            '<select name="comparison" aria-label="Filter by seed"><option value="">All works</option>',
            *(f'<option value="{key}">{badge}</option>' for key, badge in seed_names.items()),
            '<option value="Both">Both taxonomies</option></select></form>',
            f'<output aria-live="polite">{len(records)} works</output>',
            f'<a href="../data/{filename}.csv" download>CSV ↓</a></div>',
        ]
    else:
        body = ['<section class="catalogue" aria-label="'+esc(label)+'">',
                '<form class="filters" hidden><label>Search<input name="find" type="search" placeholder="All columns"></label>']
        for field, prompt in filters.items():
            values = sorted({r[field] for r in records if r[field]}, key=lambda t: (0,int(t)) if t.isdecimal() else (1,t.casefold()))
            opts = ''.join(f'<option>{esc(val)}</option>' for val in values)
            if name == 'seeds' and field == 'search':
                opts = '<option>Any root</option><option>Design incl. shared</option><option>Agency incl. shared</option>'+opts
            body.append(f'<label>{esc(prompt)}<select name="{field}"><option value="">All</option>{opts}</select></label>')
        body += ['<button type="reset">Reset</button></form>', '<div class="countbar">',
                 f'<output aria-live="polite">{len(records)} records</output>',
                 f'<a href="../data/{filename}.csv" download>Full CSV ↓</a></div>']
    body.append('<div class="table-frame" role="region" tabindex="0" aria-label="'+esc(label)+'">')
    values = [render(r) for r in records]
    assert all(len(v) == len(headers) for v in values)
    # Use stable column IDs, even when labels contain spaces or punctuation.
    columns = [name+'-'+str(i) for i in range(len(headers))]
    gt = (GT(pd.DataFrame(values, columns=columns), id='gt-'+name)
          .cols_label(**dict(zip(columns, headers))).fmt(fns=lambda v: v))
    doc = gt.as_raw_html(inline_css=False)
    html = doc[doc.index('<table '):doc.index('</table>')+8]
    html = html.replace('class="gt_table"',f'class="gt_table records {name}"')
    html = html.replace('data-quarto-disable-processing="false"','data-quarto-disable-processing="true"')
    before, tbody = html.split('<tbody',1)
    rest = iter(records)
    def row_tag(_):
        r = next(rest)
        attrs = ' '.join(f'data-{k}="{esc(r[k])}"' for k in filters)
        if name == 'seeds':
            attrs += f' data-extra="{esc(r["doi"]+" "+r["categories"])}"'
        if name == 'seed-bibliography':
            attrs += f' data-extra="{esc(r["doi"])}"'
        return ('<tr '+attrs+'>' if attrs else '<tr>')
    tbody, count = re.subn(r'<tr>', row_tag, tbody)
    assert count == len(records)
    html = before+'<tbody'+tbody
    body.extend(line.strip() for line in html.splitlines() if line.strip())
    body.append('<p class="no-match" hidden>No matches. Clear a filter or reset the list.</p></div></section>')
    fence = chr(96)*3
    (out / (name+'.md')).write_text(fence+'{=html}\n'+'\n'.join(body)+'\n'+fence+'\n',encoding='utf-8')


def source(x):
    title = esc(x['title'] or 'Title pending verification')
    if x['url']:
        assert x['url'].startswith(('http://','https://'))
        title = f'<a href="{esc(x["url"])}">{title}</a>'
    comp = {'Outside comparison':'·','Reclassified case':'Case','Excluded design work':'Excluded'}
    c=x['cluster']
    return [esc(x['citation']),f'<span title="{esc(x["categories"])}">{title}</span>',
            esc(comp.get(x['comparison'],x['comparison'])),esc(x['original'] or '·'),
            esc(x['search'] or '·'),link('clusters',c,id=c) if c else '·']


seeds=read('seeds')
table('seeds',['Reference','Work','Reading','Original','Search','Cluster'],
      dict(comparison='Reading sample',original='Original list',search='Search list',search_result='Search outcome'),
      source,'Source register',seeds)


# F1 report table. Keep the full attribution and DOI searchable without extra columns.
seed_names = {'Design': 'design seed', 'Agent': 'agent taxonomy', 'Style': 'decision-style taxonomy'}
seed_keys = {badge: key for key, badge in seed_names.items()}


def bibliography_row(r):
    authors = ('<details><summary>' + esc(r['attribution']) + '</summary>'
               '<span class="meta">' + esc(r['authors']) + '</span></details>')
    title = esc(r['title'])
    if r['url']:
        assert r['url'].startswith('https://')
        title = f'<a href="{esc(r["url"])}">{title}</a>'
    badges = ' '.join(f'<span class="pill" data-badge="{key}">{seed_names[key]}</span>'
                      for key in r['comparison'].split())
    return [authors, esc(r['year']), title, esc(r['publication']), badges]


bibliography = read('seed-bibliography')
for row in bibliography:
    row['comparison'] = ' '.join(seed_keys[tag] for tag in row['classification'].split('; '))
table('seed-bibliography', ['Authors', 'Year', 'Title', 'Publication', 'Seed'],
      {'comparison': 'Seed'}, bibliography_row, 'Seed bibliography', bibliography)


def more(x,style=False):
    other = (entry('How it works',esc(x['how']))+entry('Test',esc(x['test']))) if style else ''
    return ('<details><summary>Details</summary>'+other+
            entry('Second formulation',esc(x['form_2']))+entry('Third formulation',esc(x['form_3']))+'</details>')


table('agents',['Agent kind','Semantic definition and variants','Styles'],{},
      lambda x:[strong(x['name']),esc(x['definition'])+' '+more(x),
                link('pairs','Top five',kind=x['name'],leaders='Top five')],'Agent kinds')
table('styles',['Style','Family','Group','Semantic definition, test and variants'],dict(group='Group',family='Family'),
      lambda x:[link('pairs',x['name'],style=x['name']),esc(x['family']),esc(x['group']),
                esc(x['definition'])+' '+more(x,True)],'Decision styles')


def goal(x):
    return strong(x['complexity'])+sub('Space · '+esc(x['space']))+sub('Time · '+esc(x['time']))


def tag(x):
    return link('styles', x['style'],find=x['style'])+sub(esc(x['family']))


def pair(x):
    def lift(area):
        a=x[area+'_policy_lift']
        b=x[area+'_policy_lift_low']
        val=f'{float(a):.2f}' if a else '·'
        return [(strong(val) if x[area]=='Pass' else val),f'{float(b):.2f}' if b else '·']
    return [link('agents',x['kind'],find=x['kind']),x['rank'] or '·',
            link('styles',x['style'],find=x['style']),x['space'],x['time'],x['complexity'],
            x['n_atlas'],*lift('atlas'),x['n_design'],*lift('design'),
            link('clusters',x['main_cluster'],id=x['main_cluster'])]


pairs=read('pairs')
for r in pairs:
    r['leaders']='Top five' if r['rank'] and int(r['rank'])<=5 else 'Other pairs'
table('pairs',['Agent kind','Rank','Decision style','Space','Time','Complexity',
               'Atlas n','Lift','Lower','Design n','Lift','Lower','Cluster'],
      dict(kind='Agent kind',style='Style',complexity='Complexity',leaders='Rank',design='Design',atlas='Atlas'),
      pair,'Styles by agent',pairs)
table('earlier-ranks',['Agent','Rank','Style','Space','Time','Complexity','Works','Combinations','Share','Weak fit'],
      dict(kind='Agent kind',complexity='Earlier complexity band'),
      lambda x:[esc(x['kind']),x['rank'],link('styles',x['style'],find=x['style']),
                x['space'],x['time'],x['complexity'],x['rank_works'],str(x['denominator']),x['share'],x['weak_fit'] or '·'],
      'Earlier top five')


def desc(x):
    n = int(x['works'])
    return [x['id'],strong(x['name'])+sub(esc(x['group'])),esc(x['scope'])+' <details><summary>Tags</summary>'+entry('Agents',esc(x['agents']) or 'None at 5%')+
            entry('Styles',esc(x['styles']) or 'None at 5%')+'</details>',x['origin'],
            f'{n:,}',x['direct'],x['route'],f'{int(x["route"])/n:.1%}',f'{int(x["policy"]):,}']


table('clusters',['ID','Cluster and group','Scope','Source','Works','Roots','Design','Share','Policy'],
      dict(id='Cluster',group='Group',origin='Description',design_threshold='Design threshold'),
      desc,'Atlas clusters')
policy=sorted(read('clusters'),key=lambda x:-int(x['policy'])/int(x['works']))
peak=max(100*int(x['policy'])/int(x['works']) for x in policy)
def uptake(x):
    rate=100*int(x['policy'])/int(x['works'])
    return [link('clusters',x['id']+' · '+x['name'],id=x['id']),
            f'{int(x["works"]):,}',f'{int(x["policy"]):,}',f'{rate:.1f}<meter min="0" max="{peak}" value="{rate}" aria-label="Documents per 100 works"></meter>']
table('policy',['Cluster','Works','Documents','Per 100 works'],dict(group='Group'),uptake,'Policy uptake',policy)


def families(x):
    return (entry('Firm',rich(x['firm']))+entry('Proposed',rich(x['proposed']))) or 'None recorded'


table('s1',['Agent and decision families','Taxonomies','Other literature'],dict(kind='Agent kind'),
      lambda x:[strong(x['kind'])+families(x),
                entry('Support or leave open',rich(x['taxonomies_for']))+entry('Against',rich(x['taxonomies_against'])),rich(x['literature'])],
      'Table S1')
table('s2',['Seed and family','Decision style and example','Agent and source'],dict(seed='Seed',family='Family',agent='Agent'),
      lambda x:[strong(x['seed'])+sub(esc(x['family'])),rich(x['style'])+'<div>'+rich(x['example'])+'</div>',
                esc(x['agent'])+sub(rich(x['reference']))],'Table S2')
table('s3',['Type of work','Design seed','Agency seed'],{},
      lambda x:[strong(x['type']),rich(x['design']),rich(x['agency'])],'Table S3')

# Commit the generated includes so a fresh Quarto build needs no Python packages.
snapshots = [Path('tables.py'), *sorted(Path('data').glob('*.csv')), *sorted(out.glob('*.md'))]
digest = {p.as_posix():sha256(p.read_bytes()).hexdigest() for p in snapshots}
(out/'manifest.json').write_text(json.dumps(digest,indent=2)+'\n')
