"""Render the public CSV snapshots as searchable, progressively enhanced Quarto tables."""
import csv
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
    filename = "clusters" if name == "policy" else name
    records = read(name) if rows is None else rows
    body = ['<section class="catalogue" aria-label="'+esc(label)+'">',
            '<form class="filters" hidden><label>Search within this list<input name="find" type="search" placeholder="Type to filter"></label>']
    for field, prompt in filters.items():
        values = sorted({r[field] for r in records if r[field]}, key=lambda t: int(t) if t.isdecimal() else t.casefold())
        opts = ''.join(f'<option>{esc(val)}</option>' for val in values)
        body.append(f'<label>{esc(prompt)}<select name="{field}"><option value="">All</option>{opts}</select></label>')
    body += ['<button type="reset">Reset</button></form>', '<div class="countbar">',
             f'<output aria-live="polite">{len(records)} records</output>',
             f'<a href="../data/{filename}.csv" download>Download full CSV ↓</a></div>',
             '<div class="table-frame" role="region" tabindex="0" aria-label="'+esc(label)+'">',
             f'<table class="records {name}"><thead><tr>'+''.join(f'<th scope="col">{esc(t)}</th>' for t in headers)+'</tr></thead><tbody>']
    for row in records:
        values = render(row)
        assert len(values) == len(headers)
        fields = ' '.join(f'data-{k}="{esc(row[k])}"' for k in filters)
        cells = ''.join(f'<td data-label="{esc(t)}">{v}</td>' for t,v in zip(headers,values))
        body.append(f'<tr {fields}>{cells}</tr>')
    body.append('</tbody></table><p class="no-match" hidden>No matches. Clear a filter or reset the list.</p></div></section>')
    fence = chr(96)*3
    (out / (name+'.md')).write_text(fence+'{=html}\n'+'\n'.join(body)+'\n'+fence+'\n',encoding='utf-8')


def source(x):
    title = esc(x['title'] or 'Title pending verification')
    if x['url']:
        assert x['url'].startswith(('http://','https://'))
        title = f'<a href="{esc(x["url"])}">{title}</a>'
    return [strong(x['citation'])+f'<div>{title}</div>'+sub(esc(x['categories'])),
            esc(x['comparison']), esc(x['original']) or '∅',
            esc(x['search'] or '∅')+sub(esc(x['search_result']))+cluster(x['cluster'])]


table('seeds', ['Source','Comparison','Original list','Citation search'],
      dict(comparison='Comparison', original='Original list', search='Citation search',search_result='Search outcome'),
      source, 'Source register')


def semantic(x):
    return (esc(x['definition'])+'<details><summary>Two further formulations</summary><ol start="2">'
            +''.join('<li>'+esc(x[k])+'</li>' for k in ('form_2','form_3'))+'</ol></details>')


table('agents',['Kind of agent','Semantic definition'],{},
      lambda x: [strong(x['name'])+sub(link('pairs','See associated styles',kind=x['name'])),
                 semantic(x)],'Kinds of agents')
table('styles',['Decision style','Semantic definition and test'],dict(group='Group',family='Family'),
      lambda x:[strong(x['name'])+sub(esc(x['group'])+' · '+esc(x['family']))+sub(link('pairs','See associated agents',style=x['name'])),
                semantic(x)+entry('How it works',esc(x['how']))+entry('Test',esc(x['test']))],'Decision styles')


def goal(x):
    return strong(x['complexity'])+sub('Space · '+esc(x['space']))+sub('Time · '+esc(x['time']))


def tag(x):
    return (link('styles', x['style'],find=x['style'])+sub(esc(x['family'])))


def metric(x,area):
    start = area+'_policy_lift'
    n = int(x['n_'+area])
    if n == 0:
        return '0 works'
    values = f'{float(x[start]):,.2f}'+sub(f'Lower {float(x[start+"_low"]):,.2f}') if x[start] else 'Unavailable'
    return (('<span class="pass">Pass</span> ' if x[area]=='Pass' else '')+values
            +sub(f'{n:,} '+('work' if n==1 else 'works')))


def pair(x):
    rank = 'Rank '+x['rank'] if x['rank'] else 'Below Atlas threshold'
    return [link('agents',x['kind'],find=x['kind'])+sub(rank),
            tag(x)+sub(cluster(x['main_cluster'])),goal(x),metric(x,'atlas'),metric(x,'design')]


pairs=read('pairs')
for r in pairs:
    r['leaders']='Top five' if r['rank'] and int(r['rank'])<=5 else 'Other pairs'
table('pairs',['Agent and rank','Decision style','Goal','Atlas lift','Design lift'],
      dict(kind='Agent kind',style='Decision style',complexity='Complexity',leaders='Atlas ranking',design='Design threshold',atlas='Atlas threshold'),
      pair,'Styles by agent',pairs)
table('earlier-ranks',['Agent','Rank and style','Goal','Share of combinations'],
      dict(kind='Agent kind',complexity='Earlier complexity band'),
      lambda x:[esc(x['kind']),strong(x['rank']+'. ')+tag(x)+sub('Weak fit' if x['weak_fit'] else ''),
                goal(x),strong(x['share'])+sub(x['rank_works']+' of '+x['denominator'])],
      'Earlier top five')


def desc(x):
    n = int(x['works'])
    breakdown = (f'{int(x["route"]):,} design works ({int(x["route"])/n:.1%})'
                 +sub(x['direct']+' direct design roots')+sub(x['design_threshold'])
                 +sub(f'{int(x["policy"]):,} policy documents'))
    return [strong(x['id']+' · '+x['name'])+sub(esc(x['group'])),
            esc(x['scope'])+sub(esc(x['origin'])+' description')+
            '<details><summary>Leading tags</summary>'+entry('Agents',esc(x['agents']) or 'None at 5%')+
            entry('Styles',esc(x['styles']) or 'None at 5%')+'</details>',
            strong(f'{n:,} works')+sub(breakdown)]


table('clusters',['Cluster','Scope','Coverage'],dict(id='Cluster number',group='Group',origin='Description',design_threshold='Design threshold'),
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
