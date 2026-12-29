#!/usr/bin/env python3
"""Build the standalone Bologna guide. Pass the desired output/bologna directory."""
import argparse
from graphlib import TopologicalSorter
import json
import re
from collections import defaultdict
from html import escape
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parent
D = json.loads((ROOT / 'data.json').read_text(encoding='utf8'))
UNITS, SHEETS, TOPICS = D['units'], D['sheets'], D['topics']
LEVEL = {'L': 'Laurea Triennale', 'LM': 'Laurea Magistrale'}
STATUS = {
    'direct_catalogue': ('Direct', 'The catalogue links a teaching sheet for this unit.'),
    'same_subject_reference_only': ('Reference', 'These topics come from a same-subject offering. Check the study plan before relying on them for this unit.'),
    'integrated_course_components': ('Components', 'The teaching sheets and topics are drawn from the individual components of this integrated course.'),
    'non_teaching_activity': ('Activity', 'This study-plan entry has no separate mathematical syllabus in the catalogue.'),
}
RELATION = {'recommended':'Recommended', 'knowledge':'Prior knowledge', 'propaedeutic_stated':'Stated prerequisite'}
MATCH = {'same':'same result', 'partial':'partial match', 'general':'more general result', 'definition':'definition', 'related':'related result', 'statement':'statement only'}
LIB = {'mathlib':'Mathlib', 'tauceti':'Tau Ceti'}
GROUP = defaultdict(list)
COURSES = defaultdict(list)
GROUPS = {}
ALSO = defaultdict(list)
PARENTS = defaultdict(list)
SIDS = {}
# Lessons that need no earlier lesson: propositional logic, and three contextual ones.
START = {'27.1', '9.5', '22.1', '57.1'}
for key,t in TOPICS.items():
    GROUP[key.split('.')[0]].append(key)
    ALSO[t['title'].casefold()].append(key)
for uid,u in UNITS.items():
    SIDS[uid] = list(dict.fromkeys(u['direct_sheets'] + u['reference_sheets'] + u['component_sheets']))
    GROUPS[uid] = list(dict.fromkeys(SHEETS[s]['group'] for s in SIDS[uid] if SHEETS[s]['group']))
    for g in GROUPS[uid]:
        COURSES[g].append(uid)
    for child in u['components']:
        PARENTS[child].append(uid)

def e(s):
    return escape(str(s), quote=True)

def passage(k):
    # The typesetting lesson uses a literal input example.
    return e(TOPICS[k]['text']).replace('x^{n+1}', '<code>x^{n+1}</code>')

def link(url, label):
    return f'<a href="{e(url)}">{e(label)}</a>'

def items(rows, cls=''):
    return f'<ul class="{cls}">' + ''.join('<li>'+r+'</li>' for r in rows) + '</ul>'

def course(uid):
    return 'courses/' + uid.lower() + '/'

def topic(k):
    return 'topics/' + k.replace('.', '-') + '/'

def subject(k):
    return TOPICS[k]['title']

def group_title(g):
    u = min(COURSES[g], key=lambda uid: (not UNITS[uid]['direct_sheets'], len(UNITS[uid]['title']), uid))
    return UNITS[u]['title']

def course_link(uid):
    u = UNITS[uid]
    return link('../../'+course(uid), u['title']) + f' <small>{e(uid)} · {STATUS[u["syllabus_coverage_status"]][0]}</small>'

def topic_link(k):
    return link('../../'+topic(k), subject(k))

def foundations(k):
    if k == '27.1':
        return link('../../#truth-values','Statements and truth values')
    return 'This lesson needs no earlier one.'

def on_reference(uid):
    # The components of an integrated course whose topics come from a same-subject offering.
    return [c for c in UNITS[uid]['components'] if UNITS[c]['syllabus_coverage_status']=='same_subject_reference_only']

def sheet_heading(uid, g):
    return '<h3>'+e(', '.join(SHEETS[s]['title'] for s in SIDS[uid] if SHEETS[s]['group']==g))+'</h3>' if len(GROUPS[uid])>1 else ''

def preparation(uid):
    # Sheets with the same text appear once.
    seen={}
    for s in SIDS[uid]:
        if s in D['preparation']:
            seen.setdefault(tuple(D['preparation'][s]),s)
    body=''
    for terms,s in seen.items():
        body+=(f'<h3>{e(SHEETS[s]["title"])}</h3>' if len(GROUPS[uid])>1 else '')+items(map(e,terms))
    return '<h2>Preparation stated on the sheet</h2>'+body if body else ''

def scope(uid):
    body='<h2>What the lessons cover</h2><p>The lessons introduce topics and do not teach the whole course. This editorial comparison uses the '+D['year']+' sheet, which remains the reference for the programme.</p>'
    for g in GROUPS[uid]:
        r=D['scope'].get(g)
        if not r:
            continue
        body+=sheet_heading(uid,g)
        if 'note' in r:
            body+='<p>'+e(r['note'])+'</p>'
        if 'missing' in r:
            body+='<p><b>Not covered.</b> The lessons leave out '+e(r['missing'])+'.</p>'
        if 'partial' in r:
            body+='<p><b>Covered only in part.</b> The lessons do not fully treat '+e(r['partial'])+'.</p>'
        if 'elsewhere' in r:
            body+='<p>Lessons from other courses take up further points of the sheet.</p>'+items(map(topic_link,r['elsewhere']))
    return body

def sources(ids):
    return items(link(SHEETS[s]['url'],SHEETS[s]['title'])+f' <small>Sheet {e(s)}</small>' for s in ids)

def write(out, route, title, body, script=False):
    back = '../../' if route else ''
    dest = out/route/'index.html'
    dest.parent.mkdir(parents=True, exist_ok=True)
    nav = link('https://modernmath.com/', 'ModernMath') + link(back+'./', 'Bologna') + link(back+'./#courses','Courses') + link(back+'./#topics','Topics')
    footer = link(D['catalogue'],'UNIBO info · Mathematics') + ' · ' + link('https://modernmath.com/', 'ModernMath')
    js = '<script defer src="search.js"></script>' if script else ''
    dest.write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · Bologna · ModernMath</title>
<link rel="stylesheet" href="{back}guide.css">{js}</head>
<body><a class="skip" href="#content">Skip to content</a><nav aria-label="Site">{nav}</nav>
<main id="content">{body}</main>
<footer>Independent study guide · University of Bologna Mathematics · {D['year']}<br>{footer}</footer></body></html>
''', encoding='utf8')

def index():
    body = f'''<p class="eyebrow">University of Bologna · Mathematics · {D['year']}</p>
<h1>Bologna mathematics</h1>
<p class="intro">Explore {len(UNITS)} study-plan entries across both degrees. Each of the {len(TOPICS)} topic pages places a short mathematical explanation in its course context.</p>
<p>Start with a course or {link('#topics','browse by topic')}. The same subject can have different examples and background in different courses. The lessons do not teach whole courses, and each course page says what they leave out.</p>
<div class="filters" hidden><label>Find a course or topic<input type="search" id="q" placeholder="Try Algebra, 6061 or Schur" autocomplete="off"></label>
<label>Degree<select id="degree"><option value="">Both degrees</option><option value="L">Laurea Triennale</option><option value="LM">Laurea Magistrale</option></select></label>
<label>Sheet type<select id="type"><option value="">All types</option>{''.join('<option>'+v[0]+'</option>' for v in STATUS.values())}</select></label>
<button type="button" id="clear">Reset</button></div><p id="count" role="status"></p>
<h2 id="courses">Courses and activities</h2><details><summary>How to read the course list</summary>
<p>Each entry uses its programme code and unit code. Programme 6061 covers the earlier bachelor's cohort and 6649 the newer programme. Programme 6730 is the master's degree.</p>
{items(f'<b>{v[0]}.</b> {v[1]}' for v in STATUS.values())}
<p>Topic order follows the catalogue. The examples, foundations and links are editorial study aids. Consult the official teaching sheets for reading lists and requirements.</p></details>'''
    for level,name in LEVEL.items():
        ids = sorted((uid for uid,u in UNITS.items() if u['level']==level), key=lambda uid: (UNITS[uid]['title'].casefold(),uid))
        body += f'<section><h3>{name} <small>{len(ids)} entries</small></h3><ul class="index">'
        for uid in ids:
            u = UNITS[uid]
            kind = STATUS[u['syllabus_coverage_status']][0]
            keys = [k for g in GROUPS[uid] for k in GROUP[g]]
            extra = ' · '.join(x for x in (uid,u['cfu']+' CFU' if u['cfu'] else '',u['ssd']) if x)
            body += f'''<li data-id="{e(uid)}" data-level="{level}" data-type="{kind}" data-keys="{' '.join(keys)}">
<div>{link(course(uid),u['title'])}<small>{e(extra)}</small></div><div>{kind}<small>{len(keys)} topics</small></div></li>'''
        body += '</ul></section>'
    body += '<h2 id="topics">Topics by course context</h2><p>'+link('#content','Back to search')+'</p><ul class="index topics">'
    for k in sorted(TOPICS,key=lambda k:(subject(k).casefold(),k)):
        g = k.split('.')[0]
        body += f'<li data-key="{k}"><div>{link(topic(k),subject(k))}<small>{e(group_title(g))}</small></div></li>'
    return body+"""</ul><h2 id="truth-values">Statements and truth values</h2>
<p>A statement is a sentence that can be true or false. “Five is even” is a statement with value false. “Is five even?” is a question. A sentence with a free variable, such as “n is even”, receives a truth value once we specify the integer n.</p>"""

def unit_page(uid):
    u=UNITS[uid]
    name,desc=STATUS[u['syllabus_coverage_status']]
    info=[uid, u['cfu']+' CFU' if u['cfu'] else '', u['ssd'], 'Cohort '+', '.join(u['cohorts']) if u['cohorts'] else '']
    body=f'''<p class="eyebrow">{LEVEL[u['level']]} · {D['year']}</p>
<h1>{e(u['title'])}</h1><p class="meta">{e(' · '.join(filter(None,info)))}</p>
<p><b>{name}.</b> {desc}</p>'''
    if on_reference(uid):
        body+='<p><b>Reference components.</b> The topics of these components come from a same-subject offering. Check the study plan before relying on them.</p>'+items(map(course_link,on_reference(uid)))
    info_url='https://unibo.info/matematica/magistrale/'+u['code']+'/' if u['level']=='LM' else 'https://unibo.info/departments/mat/?course='+uid
    body+='<p>'+link(info_url, 'UNIBO info course page')+'</p>'
    if not u['active']:
        body+='<p class="muted">Listed in the study plan. Confirm availability for this cohort with the university.</p>'
    if u['components']:
        body+='<h2>Course components</h2>'+items(map(course_link,u['components']))
    if PARENTS[uid]:
        body+='<h2>Part of</h2>'+items(map(course_link,PARENTS[uid]))
    if u['prerequisite_courses']:
        body+='<h2>Catalogue background</h2>'+items(RELATION[r['type']]+' · '+course_link(r['id'])+(f' <small>· {e(r["note"])}</small>' if 'note' in r else '') for r in u['prerequisite_courses'])
    body+=preparation(uid)
    if GROUPS[uid]:
        body+=scope(uid)+'<h2>Study sequence</h2>'
        for g in GROUPS[uid]:
            body+=sheet_heading(uid,g)
            body+='<ol class="sequence">'
            for k in GROUP[g]:
                body+=f'<li><strong>{topic_link(k)}</strong><p>{passage(k)}</p>'
                links=[topic_link(r) for r in TOPICS[k]['background']] or [foundations(k)]
                body+='<small>Suggested background · '+' · '.join(links)+'</small></li>'
            body+='</ol>'
    elif SIDS[uid]:
        body+='<p>This activity has no listed mathematical topics. See the linked sheet for its requirements.</p>'
    if SIDS[uid]:
        body+='<h2>Teaching sheets and reading lists</h2><p>Follow the university links for bibliographies where supplied.</p>'+sources(SIDS[uid])
    plans=[]
    for url in u['sources']:
        code=url.rstrip('/').split('/')
        plans.append(link(url, 'Study plan · '+code[-1]+' · '+ '/'.join(code[-3:-1])))
    if u['course_url']:
        plans.insert(0,link(u['course_url'],'University course lookup'))
    return body+'<h2>Official study plans</h2>'+items(plans)

def formal(t):
    body=''
    if t['pages']:
        body+='<h2>Related ModernMath pages</h2>'
        if t.get('context'):
            body+='<p>'+e(t['context'])+'</p>'
        if any(t['pages'].values()):
            body+='<p>Each Lean declaration below is cited for an item on the linked background page. The match label compares the code with that item, and says nothing about this lesson. Where an item cites several declarations, the label describes them together and only one is shown.</p>'
        elif not t['modules']:
            body+='<p class="muted">No corresponding Lean source was verified for this topic.</p>'
        for pid,ids in t['pages'].items():
            page=D['pages'][pid]
            body+='<h3>'+link(page['url'],page['title'])+'</h3>'
            rows=[]
            for lid in ids:
                r=D['links'][lid]
                group=f' · one of {r["group"]} declarations' if 'group' in r else ''
                rows.append(f'<code>{link(r["url"],r["decl"])}</code><small>{LIB[r["source"]]} · {e(MATCH[r["match"]])}{group} · {e(r["label"])}</small>')
            if rows:
                body+=items(rows,'lean')
    if t['modules']:
        body+='<h2>Related Lean modules</h2><p>These files provide supporting definitions or results, which may be narrower or broader than this lesson. The links point to specific repository revisions.</p>'
        body+=items('<code>'+link(m['url'],m['module'])+'</code> <small>'+LIB[m['source']]+(' · '+e(m['note']) if 'note' in m else '')+'</small>' for m in (D['modules'][key] for key in t['modules']))
    if not body:
        body='<p class="muted">No corresponding ModernMath page or Lean source was verified for this topic.</p>'
    return body

def topic_page(key):
    t=TOPICS[key]
    g=key.split('.')[0]
    seq=GROUP[g]
    n=seq.index(key)
    body=f'''<p class="eyebrow">{e(group_title(g))} · Topic {n+1} of {len(seq)}</p>
<h1>{e(t['title'])}</h1><p class="intro">{passage(key)}</p>'''
    adjacent=[]
    if n: adjacent.append('Previous · '+topic_link(seq[n-1]))
    if n+1<len(seq): adjacent.append('Next · '+topic_link(seq[n+1]))
    if adjacent: body+='<div class="adjacent">'+''.join('<div>'+a+'</div>' for a in adjacent)+'</div>'
    found=t['background']
    body+='<h2>Suggested foundations</h2>'
    if found:
        body+=items(topic_link(k)+' · '+passage(k) for k in found)
    else:
        body+='<p>'+foundations(key)+'</p>'
    body+='<h2>Course context</h2>'+items(map(course_link,COURSES[g]))
    other=[k for k in ALSO[t['title'].casefold()] if k!=key]
    if other:
        body+='<h3>Other treatments</h3>'+items(link('../../'+topic(k),group_title(k.split('.')[0])) for k in other)
    body+=formal(t)
    return body+'<h2>University sheets and reading lists</h2>'+sources([s for s,sheet in SHEETS.items() if sheet['group']==g])

def main(out):
    if len(UNITS)!=184 or len(TOPICS)!=567 or set(COURSES)!=set(GROUP):
        raise ValueError('Unexpected catalogue coverage')
    if any(not re.fullmatch('[A-Za-z0-9-]+',uid) for uid in UNITS) or any(not re.fullmatch(r'[0-9]+\.[0-9]+',k) for k in TOPICS):
        raise ValueError('Unexpected URL key')
    graph = {k:t['background'] for k,t in TOPICS.items()}
    if set(TopologicalSorter(graph).static_order()) != set(TOPICS):
        raise ValueError('Unknown topic in background graph')
    if {k for k,v in graph.items() if not v} != START:
        raise ValueError('Unexpected starting point for foundations')
    if set(D['scope'])-set(GROUP) or set(D['preparation'])-set(SHEETS):
        raise ValueError('Unknown sheet or group in the coverage notes')
    write(out,'','Mathematics courses',index(),True)
    for uid,u in UNITS.items():
        write(out,course(uid),u['title']+' · '+uid,unit_page(uid))
    for key,t in TOPICS.items():
        write(out,topic(key),t['title']+' · '+group_title(key.split('.')[0]),topic_page(key))
    for name in ('guide.css','search.js'):
        copyfile(ROOT/name,out/name)
    print(f'Built {len(UNITS)} course entries and {len(TOPICS)} topic pages in {out}')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path,help='Destination ending in /bologna')
    main(parser.parse_args().output)
