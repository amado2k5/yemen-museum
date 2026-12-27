"""Fetch single Wikidata items (and all items tied to named states) into wikidata/entities-extra/.
  request_items.py <label> <state ids, comma separated or -> <item ids, comma separated or ->"""
import gzip,json,os,sys,time,urllib.parse,urllib.request
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wikidata import sparql,qids
R=os.environ['MUSEUM_RAW']; lab,st,it=sys.argv[1:4]; st=[x for x in st.split(',') if x!='-']; want={x for x in it.split(',') if x!='-'}|set(st)
if st:
    v=' '.join('wd:'+x for x in st)
    want|=set(qids(sparql(f"SELECT DISTINCT ?i WHERE {{ VALUES ?s {{ {v} }} {{ ?i wdt:P17|wdt:P27|wdt:P361|wdt:P2348|wdt:P495|wdt:P53|wdt:P1001 ?s }} UNION {{ ?p wdt:P1001 ?s . ?i wdt:P39 ?p }} UNION {{ ?i wdt:P39 ?s }} }}")))
have=set()
with gzip.open(R+'/index/wikidata/compact.jsonl.gz','rt') as f:
    for l in f: have.add(json.loads(l)['id'])
todo=sorted(want-have); out=[]
for i in range(0,len(todo),50):
    u='https://www.wikidata.org/w/api.php?'+urllib.parse.urlencode({'action':'wbgetentities','ids':'|'.join(todo[i:i+50]),'format':'json','maxlag':5})
    out+=[e for e in json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'islam.museum research (https://islam.museum)'}),timeout=60))['entities'].values() if 'missing' not in e]; time.sleep(.5)
print('wanted',len(want),'new',len(todo),'fetched',len(out))
if out:
    p=f'{R}/wikidata/entities-extra/part-{lab}.jsonl.gz'; assert not os.path.exists(p)
    with gzip.open(p,'wt') as f: f.write(''.join(json.dumps(e,ensure_ascii=False)+'\n' for e in out))
