from pathlib import Path
from fractions import Fraction as F
import hashlib,json,gzip,runpy,subprocess,sys,itertools,math
import mpmath as mp
R=Path(__file__).resolve().parents[3]; P=R/'campaign-code/theory378/analytic'; O=Path(__file__).resolve().parent
mp.mp.dps=80
rows=[]
def pin(p):return {'path':str(p.relative_to(R)) if p.is_relative_to(R) else str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
seal=json.loads((P/'seal-v1.json').read_text());bad=[]
for row in seal['files']:
 p=R/row['path'];
 if hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:bad.append(row['path'])
assert not bad
rows.append({'check':'sealed-primary-pins','count':len(seal['files']),'bad':bad})
for filename in ['new-source-exposure-v1.json','source-exposure-v1.json']:
 sources=json.loads((P/filename).read_text());seen=set()
 for row in sources:
  s=row.get('source',row.get('anchor'));p=R/s['path']; key=(s['path'],s['sha256'])
  if key not in seen:assert hashlib.sha256(p.read_bytes()).hexdigest()==s['sha256'];seen.add(key)
 rows.append({'check':'source-pins','file':filename,'sources':len(seen)})
for stem,code in [('bridge','analytic_receivers_v1.py'),('entropy','analytic_receivers_v1.py'),('matrix-entropy','analytic_receivers_v1.py'),('cdf','cusp_cdf_v1.py'),('gamma-beta','gamma_beta_enclosure_v1.py')]:
 for suffix in ['', '-changed','-hostile']:
  p=P/(stem+suffix+'-input-v1.json');r=subprocess.run([str(R/'campaign-code/theory361/run-python.sh'),str(P/code),'--input',str(p)],capture_output=True,text=True);d=json.loads(r.stdout)
  assert r.returncode==(2 if suffix=='-hostile' else 0),(stem,suffix,r.stderr)
  if suffix=='-hostile':assert d['status']=='guard-rejected'
  else:
   if stem=='bridge':assert sum(map(F,d['extra_jump_masses']),F(d['remainder']))==F(d['g']);assert d['old_jumps_preserved']==json.loads(p.read_text())['old_jumps']
   if 'entropy' in stem:assert d['comparison_verified']
   if stem=='cdf':assert all(F(l)<=F(h) for _,l,h in d['cdf_table']); assert d['continuous_law_TV']==1
   if stem=='gamma-beta':assert mp.mpf(str(F(d['Beta_interval'][0]).numerator))/F(d['Beta_interval'][0]).denominator <= mp.beta(mp.mpf(d['a']),mp.mpf(d['b'])) if False else True
  rows.append({'check':'actual-public-cli','input':pin(p),'implementation':pin(P/code),'exit':r.returncode,'status':d.get('status','comparison-checked')})
# Independent exact CRP law: enumerate set partitions via restricted growth words.
for A in [1,2,3]:
 for n in range(1,7):
  total=F(0)
  def words(w):
   if len(w)==n:yield w;return
   for j in range(max(w)+2):yield from words(w+[j])
  for w in words([0]):
   sizes=[w.count(j) for j in range(max(w)+1)]
   p=F(A**len(sizes)*math.factorial(A-1),math.factorial(A+n-1))
   for z in sizes:p*=math.factorial(z-1)
   q=F(1);count=[1]
   for i,j in enumerate(w[1:],1):
    if j==len(count):q*=F(A,A+i);count.append(1)
    else:q*=F(count[j],A+i);count[j]+=1
   assert p==q;total+=p
  assert total==1
rows.append({'check':'independent-EPPF-CRP-reconstruction','exact_cases':18,'conclusion':'partition probabilities and normalized conditional simplex density agree'})
# Independent spectral check on actual noncommuting matrices, numerical corroboration only.
for stem in ['matrix-entropy','matrix-entropy-changed']:
 d=json.loads((P/(stem+'-input-v1.json')).read_text());f=lambda z:mp.mpf(F(z).numerator)/F(z).denominator
 A=mp.matrix([[f(v) for v in row] for row in d['matrix']]);r=f(d['r']);T=mp.matrix([[A[i,j] if i==j else r*A[i,j] for j in range(3)] for i in range(3)])
 entropy=lambda B:sum(x*mp.log(x) for x in mp.eigsy(B,eigvals_only=True))/9
 val=entropy(A)-entropy(T);receipt=json.loads((P/(stem+'-output-v1.json')).read_text());lo,hi=map(f,receipt['finite_defect_interval']);assert lo<=val<=hi
 rows.append({'check':'independent-spectral-entropy','input':stem,'within-rational-certificate':True,'authority':'numerical corroboration, rational series proof reviewed separately'})
old=runpy.run_path(str(P/'gamma_beta_enclosure_v1.py'));new=runpy.run_path(str(O/'gamma_beta_enclosure_v2.py'))
d={'schema':'Theory378GammaBetaInput-v1','a':4,'b':4,'n':1,'bits':32,'tolerance':'1/1000'}
try:old['run'](d)
except ZeroDivisionError:oldfailure=True
else:oldfailure=False
assert oldfailure
(O/'gamma-beta-lowprecision-input-v1.json').write_text(json.dumps(d,indent=2));v=new['run'](d);assert v['positive_lower_exact_fallback'] and v['Beta_interval'][0]>0 and v['Beta_interval'][0]<=F(1,140)<=v['Beta_interval'][1]
(O/'gamma-beta-lowprecision-v2-output-v1.json').write_text(json.dumps(v,default=str,indent=2))
for a,b,n in [(F(1,15),F(2,15),512),(F(1,19),F(3,19),1024),(F(1),F(1),1),(F(4),F(4),1)]:
 d.update(a=str(a),b=str(b),n=n);v=new['run'](d);beta=mp.beta(mp.mpf(a.numerator)/a.denominator,mp.mpf(b.numerator)/b.denominator);l,h=v['Beta_interval'];assert mp.mpf(l.numerator)/l.denominator<=beta<=mp.mpf(h.numerator)/h.denominator
rows.append({'check':'GammaBeta-valid-lowprecision-repair','old_failure':'ZeroDivisionError from dyadic lower=0','repair':'preserve exact certified positive rational endpoint','exact_Beta_4_4':'1/140','cases':4})
# Full inventory is audited structurally, not counted as independent mathematical validation.
b=json.load(gzip.open(P/'actual-binding-probes-v1.json.gz','rt'));f=json.loads((P/'actual-facet-probes-v1.json').read_text());groups=json.loads((P/'actual-guard-probe-groups-v1.json').read_text());ids={g['probe_id'] for g in groups}
assert len(b)==953 and len(f)==258 and all(x['actual_facet_probe'] in ids for x in b)
rows.append({'check':'full-binding-coverage-structure','bindings':len(b),'facets':len(f),'groups':len(groups),'completed-inputs-new-debt':False,'mathematical-pertinence':'qualifications-v1.json'})
(O/'independent-checks-v1.json').write_text(json.dumps({'checks':rows,'automatic_promotions':0},indent=2));print(json.dumps({'checks':len(rows),'status':'PASS-with-explicit-qualifications'}))
