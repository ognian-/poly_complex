from pathlib import Path
import json,subprocess,datetime,concurrent.futures,time
D=Path(__file__).parent
qs=[('stopping','Can a fractional-moment bound make the original heavy-tailed Gamma GEM recorder selection two-sided with explicit error and cost?','Gamma GEM fractional moment tail stopping selected recorder'),('entropy','Does the actual infinite initial entropy-production state regularize at positive time; can conditional entropy projections control integrable dissipation?','normal UHF conditional entropy positive time dissipation'),('phase','Can weaker phasewise AF actions meet source amenability hypotheses despite fixed unequal central PF masses?','AF phasewise free group amenable action invariant state'),('witt','What exact F V d products and relations can be produced beyond the positive singular de Rham Witt kernel?','positive de Rham Witt quotient kernel F V differential'),('metric','Can actual period matrices determine Hodge-star operators on marked NS Prym components?','period matrix Prym Hodge star polarization holomorphic deck'),('selected','Can fractional Gamma selection use a positive mixture of integer shapes and certified complex Laplace derivatives?','Gamma fractional shape selection Laplace Fubini mixture')]
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
(D/'prospective-questions-v1.json').write_text(json.dumps({'schema':'Theory421AnalyticProspectiveQuestions-v1','frozen_utc':now(),'questions':[{'id':i,'question':q,'query':s,'candidate_status':'unselected','falsifier':'Exact receiver failure or missing marked input; bounded result only'} for i,q,s in qs],'automatic_promotions':0},indent=2)+'\n')
def query(item):
 i,q,s=item; rows=[]
 for kind,cmd in [('atlas',['python','-B','apoly/current_atlas_search_417.py','--config','theory420-search-current-v1.json','query',s,'--reviewed-only','--limit','4']),('corpus',['python','-B','apoly/corpus_card_search.py',s,'--limit','3'])]:
  st=now();p=subprocess.run(cmd,text=True,capture_output=True,timeout=240);path=D/f'query-{i}-{kind}-v1.json';path.write_text(p.stdout);(D/f'query-{i}-{kind}-stderr-v1.txt').write_text(p.stderr);rows.append({'id':i,'kind':kind,'command':cmd,'started_utc':st,'finished_utc':now(),'returncode':p.returncode,'output':str(path)})
 return rows
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 rows=[r for rr in ex.map(query,qs) for r in rr]
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(rows,indent=2)+'\n');print([(r['id'],r['kind'],r['returncode'])for r in rows])
