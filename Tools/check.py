#!/usr/bin/env python3
"""Integrity checks for the tables. Run before adding people: python3 Tools/check.py [name ...]
With names, reports whether anyone of that name is already in the tree."""
import csv,sys,collections,math,re
D='Tables/'
T={n:list(csv.DictReader(open(D+n+'.csv'))) for n in ['Sources','People','Relationships','Events','Questions']}
P={r['id']:r for r in T['People']}; S={r['id'] for r in T['Sources']}
if len(sys.argv)>1:
    hay={}
    for r in T['People']:
        for k in [r['name']]+r['aliases'].split('|'):
            if k.strip(): hay.setdefault(k.strip().lower(),[]).append(r['id'])
    for q in sys.argv[1:]:
        ql=q.strip().lower()
        hits=[(k,v) for k,v in hay.items() if ql in k or k in ql]
        print(('ALREADY IN TREE: ' if hits else 'not found:       ')+q, hits[:6] if hits else '')
    sys.exit(0)
bad=[]
def err(*a): bad.append(' '.join(str(x) for x in a))
for n,rows in T.items():
    c=collections.Counter(r['id'] for r in rows)
    for k,v in c.items():
        if v>1: err(n,'duplicate id',k)
for n in ['People','Relationships','Events','Questions']:
    for r in T[n]:
        for s in filter(None,r['source_ids'].split('|')):
            if s not in S: err(n,r['id'],'unknown source',s)
        for k in ('from_id','to_id'):
            if k in r and r[k] not in P: err(n,r['id'],'unknown person',r[k])
        if 'person_ids' in r:
            for q in filter(None,r['person_ids'].split('|')):
                if q not in P: err(n,r['id'],'unknown person',q)
nm=collections.Counter(r['name'].strip().lower() for r in T['People'])
for k,v in nm.items():
    if v>1: err('duplicate display name:',k)
seen=set()
for r in T['Relationships']:
    if r['from_id']==r['to_id']: err('self relationship',r['id'])
    k=(r['from_id'],r['to_id'],r['type'])
    if k in seen: err('duplicate relationship',r['id'],k)
    seen.add(k)
    if r['status']=='supported':
        for q in (r['from_id'],r['to_id']):
            if P[q]['status']=='lead': err('supported row',r['id'],'holds lead person',q)
liv={i for i in P if P[i]['privacy']=='living'}
for r in T['People']:
    if r['id'] in liv and not re.fullmatch(r'Living: name only\.?',r['notes'].strip()):
        err('living person carries detail',r['id'])
b={};d={}
for r in T['Events']:
    if not r['sort_year']: continue
    y=int(r['sort_year'])
    for q in r['person_ids'].split('|'):
        if r['event']=='Birth': b[q]=min(b.get(q,y),y)
        elif r['event']=='Death': d.setdefault(q,y)
    if set(r['person_ids'].split('|'))&liv and r['event'] in('Birth','Death','Marriage'):
        err('living person in a',r['event'],'event',r['id'])
par=collections.defaultdict(list); parsup=collections.defaultdict(list)
for r in T['Relationships']:
    if r['type']=='parent':
        par[r['to_id']].append(r['from_id'])
        if r['status']=='supported': parsup[r['to_id']].append(r['from_id'])
for i in P:
    if i in b and i in d:
        if d[i]<b[i]: err('dies before birth',i)
        if d[i]-b[i]>110: err('lifespan over 110',i,b[i],d[i])
    # more than two parents is fine when the extras are leads: that is how rival
    # hypotheses are recorded. Only supported rows should be limited to two.
    if len(parsup[i])>2: err('more than two SUPPORTED parents',i,len(parsup[i]))
    for q in parsup[i]:
        if i in b and q in b and b[i]-b[q]<13: err('parent too young',q,'->',i,b[q],b[i])
        if i in b and q in d and d[q]<b[i]-1: err('parent dead before child born',q,'->',i)
print('rows:',{k:len(v) for k,v in T.items()})
print('problems:',len(bad))
for x in bad: print('  !',x)
sys.exit(1 if bad else 0)
