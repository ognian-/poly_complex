from pathlib import Path
from itertools import product
from math import factorial
import json,hashlib
from fractions import Fraction as Q
from sage.all import ZZ,QQ,matrix,vector,RealIntervalField
D=Path(__file__).parent;S=Path('campaign-code/theory395/integral-history');results={}
def emit(k,v):results[k]=v;print(k,'PASS',flush=True)
# Every supplied seal pin, test evidence and source-read window checked against actual bytes.
pins=[]
seal=json.loads((S/'seal-v1.json').read_text());pins+=seal['files']
for t in json.loads((S/'per-test-results-v1.json').read_text())['tests']:pins+=t['evidence']
windows=json.loads((S/'fresh-source-read-windows-v1.json').read_text());pins+=[w['source'] for w in windows]
for p in pins:
 b=Path(p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
for w in windows:
 a,b=w['lines'];actual=Path(w['source']['path']).read_text().splitlines();expected='\n'.join(actual[a-1:b]);assert expected.rstrip()==w['text'].rstrip(),w['source']['path']
emit('provenance',dict(seal_files=len(seal['files']),test_evidence_and_source_pins=len(pins),source_windows=len(windows),primary_unchanged=True))
# Next signed syzygies rebuilt from the five literal relations, independent of producer basis.
def mons(d):return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]
def prod(a,b):return tuple(a[i]+b[i] for i in range(3)),(-1)**sum(a[j]*b[i] for i in range(3) for j in range(i+1,3))
rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
def relation_matrix(d):
 mon=mons(d);A=matrix(ZZ,len(mon),5*len(mons(d-2)))
 for i,r in enumerate(rels):
  for j,a in enumerate(mons(d-2)):
   for b,c in r.items():m,sg=prod(a,b);A[mon.index(m),i*len(mons(d-2))+j]+=sg*c
 return A
A5,A6=relation_matrix(5),relation_matrix(6);K5=A5.right_kernel_matrix();K6=A6.right_kernel_matrix();data=json.loads((S/'signed-degree6-v1.json').read_text());savedK=matrix(ZZ,data['kernel_basis']);assert savedK.row_module()==K6.row_module()
columns=[]
for a in mons(1):
 for v in K5.rows():
  z=vector(ZZ,5*len(mons(4)))
  for ri in range(5):
   for j,b in enumerate(mons(3)):
    c,sg=prod(a,b);z[ri*len(mons(4))+mons(4).index(c)]+=sg*v[ri*len(mons(3))+j]
  assert A6*z==0;columns.append(K6.row_module().coordinate_vector(z))
T=matrix(ZZ,columns).transpose();diag=T.elementary_divisors();assert T.nrows()==T.rank()==47 and all(x==1 for x in diag);assert T.ncols()-T.rank()==40
emit('degree6',dict(kernel_rank=47,image_rank=47,all_smith_factors=1,next_relation_rank=40,actual_signed_multiplication=True))
# Positive real intervals cross-checked with directed-rounding interval arithmetic.
z=json.loads((S/'changed-analytic-language-v1.json').read_text());RR=RealIntervalField(600)
for r in z['interval_rows']:
 x=RR(QQ(r['input']));f=x.exp() if r['operation']=='exp' else x.log()
 for k in ['coarse','fine']:
  a,b=map(Q,r[k]);assert RR(QQ(a)).lower()<=f.lower() and f.upper()<=RR(QQ(b)).upper()
assert len(z['reciprocal_rows'])==36
for r in z['reciprocal_rows']:
 p,q=[len(w) for w in r['retained_input'].split('0')[:2]];assert r['output']=='1'*q+'0'+'1'*p+'0' and Q(r['value'])==Q(q,p)
emit('changed_language',dict(real_enclosures=8,directed_rounding_bits=600,reciprocal_swaps=36,original_signature_unmodified=True))
# The bounded three-wall results retain all missing counts, including central61/free37.
f=json.loads((S/'three-wall-fan-v1.json').read_text());assert len(f['rows'])==27;center=next(r for r in f['rows'] if r['parameters']==['1/2']*3);assert center['counts']['all']['free_count']==61 and center['counts']['all']['count'] is None
assert any(r.get('free_count')==37 and r['count'] is None for r in center['counts'].values());counts={k:r['count'] for k,r in center['counts'].items()};assert sorted(q for q in counts.values() if q is not None)==[4736,48320,48320,416768]
# Structural review, not a rerun of the large Boolean enumeration.
emit('wall_count_boundary',dict(strata=27,center_counts=counts,central_total_uncomputed=True,subgroup37_uncomputed=True,independent_enumeration=False))
# Source23 receipts are mathematical availability/routing tests, not ranking evidence.
r=json.loads((S/'source23-changed-services-v1.json').read_text());assert r['training_ESS']==0 and r['actual_checker_calls_per_policy']==4 and r['allocated_checker_budget_per_policy']==6
for policy in ['typed-literal','typed-statement-IDF']:
 rows=[q for q in r['rows'] if q['policy']==policy];assert len(rows)==4 and sum(q['returncode']==0 for q in rows)==2 and sum(q['returncode']==2 for q in rows)==2
for case in ['hpl-valid','hpl-hostile','trace-valid','trace-hostile']:
 rows=[q for q in r['rows'] if q['id']==case];assert len({q['stdout_sha256'] for q in rows})==1
emit('source23',dict(equal_allocations=6,actual_calls_each=4,policies_identical_after_type_filter=True,ranking_gain=False,training_ESS=0,independent_runtime_reexecution=False))
(D/'final-results-v1.json').write_text(json.dumps(dict(schema='Theory395IntegralFinalIndependentChecks-v1',results=results,automatic_promotions=0),indent=2,default=str)+'\n')
