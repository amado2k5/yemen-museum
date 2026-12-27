"""Which kinds of event does must_not_miss.py leave out? Items with a date or a participant in the land whose types are not in EVENT.
  MUSEUM_RAW=<folder> python3 scripts/event_gaps.py algeria Q262,Q218272,Q3045696"""
import gzip,json,collections,re,sys,os
R=os.environ['MUSEUM_RAW']; I={}
for l in gzip.open(R+'/index/wikidata/compact.jsonl.gz','rt'):
    d=json.loads(l); I[d['id']]=d
g={}; exec(re.search(r'^EVENT = \{.*?\}',open(R+'/scripts/must_not_miss.py').read(),re.S|re.M)[0],g); EV=g['EVENT']; L=set(sys.argv[2].split(','))
S=lambda d,k:{x if isinstance(x,str) else x.get('id') for x in d.get(k,[]) or []}
C=collections.Counter(); ex=collections.defaultdict(list); n=lambda d:(d['label'].get('en') or d['label'].get('fr') or d['label'].get('ar') or '?')[:34]
for d in I.values():
    k=S(d,'instance_of')
    if 'Q5' in k or k&EV or not (d.get('date') or d.get('start') or d.get('participant')): continue
    if not (L & (S(d,'country')|S(d,'location'))): continue
    for x in k: C[x]+=1; ex[x].append((d.get('sitelinks',0),n(d)))
for q,c in C.most_common(130): print(q,n(I[q]) if q in I else '?',c,[b for a,b in sorted(ex[q],reverse=True)[:4]])
for q in('Q200790','Q2629782','Q1071266'):
    if q in I: print(q,I[q].get('instance_of'),I[q].get('country'),I[q].get('start'),list(I[q]))
