"""Validate minimized report shape/units, not the truth of source evidence."""
import argparse,datetime,json,math
from urllib.parse import urlsplit,parse_qsl
FIELDS={'mode','site','title','updatedAt','notice','schedule','visibility','performance','ai','actions','checklist','evidence','changes','limitations'}
def number(v,integer=False,minimum=0,maximum=None):
 if v is None:return
 assert type(v) in (int,float) and math.isfinite(v) and v>=minimum and (not integer or int(v)==v) and (maximum is None or v<=maximum),'Invalid metric value/unit'
def date(v):return datetime.date.fromisoformat(v)
def validate(d):
 assert isinstance(d,dict) and set(d)==FIELDS and d['mode'] in ('demo','real','unavailable')
 assert isinstance(d['site']['name'],str) and d['site']['name'] and all(isinstance(d[k],str) for k in ('title','notice','schedule'))
 v=d['visibility'];assert set(v['periods'])=={'daily','weekly','monthly'} and isinstance(v['source'],str) and isinstance(v['timezone'],str)
 for name,n in (('daily',1),('weekly',7),('monthly',30)):
  p=v['periods'][name]
  if p is None:continue
  for key in ('current','previous'):
   w=p[key]
   if w is None:continue
   start,end=date(w['start']),date(w['end']);assert (end-start).days+1==n
   assert isinstance(w['days'],list) and len(set(w['days']))==len(w['days']) and all(start<=date(s)<=end for s in w['days'])
   m=w['metrics'];assert set(m)=={'clicks','impressions','position'}
   number(m['clicks'],True);number(m['impressions'],True);number(m['position'],minimum=1)
   if m['clicks'] is not None and m['impressions'] is not None:assert m['clicks']<=m['impressions']
   if m['impressions']==0:assert m['position'] is None,'Position has no observed denominator'
 for key in ('before','after'):
  p=d['performance'][key];number(p['mobileScore'],maximum=100);number(p['lcpSeconds'])
 a=d['ai'];counts=[a[k] for k in ('planned','attempted','eligibleCompleted','citedAnswers')]
 if any(v is not None for v in counts):
  assert all(v is not None for v in counts)
  for v in counts:number(v,True)
  assert counts==sorted(counts,reverse=True),'Invalid AI observation denominators'
 ids=[]
 for r in d['checklist']:
  assert r['status'] in ('Done','Pending','Blocked') and all(isinstance(r[k],str) and r[k] for k in ('id','title','area','evidence','next','owner','doneWhen'));ids.append(r['id'])
 assert len(set(ids))==len(ids),'Duplicate task identity'
 for a in d['actions']:assert a['tone'] in ('good','warn','bad','unknown') and all(isinstance(a[k],str) and a[k] for k in ('title','state','detail','next'))
 for e in d['evidence']:
  for source in e.get('sources',[]):
   u=urlsplit(source['url']);assert u.scheme=='https' and u.hostname and not u.username and not u.password
   assert not any(k.lower() in ('token','key','api_key','apikey','access_token','password','secret') for k,_ in parse_qsl(u.query)),'Credential-like source URL'
 assert isinstance(d['changes'],list) and isinstance(d['limitations'],list)
 return d
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('file');args=p.parse_args();validate(json.load(open(args.file,encoding='utf-8')));print('Report structure and measurement units valid; source truth still requires review.')
