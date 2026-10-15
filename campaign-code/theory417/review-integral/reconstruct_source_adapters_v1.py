from sage.all import *
from pathlib import Path
from random import Random
from itertools import product
from collections import Counter
import json,importlib.util,hashlib
D=Path(__file__).parent
src=(D/'reconstruct_algebra_v1.py').read_text();env={};exec(src[src.index('def ks('):src.index('rows=[]')],globals());rng=Random(9271)
gs=[tuple(tuple(ZZ(rng.randrange(-4,5))for _ in range(3))for _ in range(8))for _ in range(13)]
def boundary(gs):
 terms=[gs[1:]]+[gs[:i]+(multiply(gs[i],gs[i+1]),)+gs[i+2:] for i in range(len(gs)-1)]+[gs[:-1]]
 c=Counter()
 for i,f in enumerate(terms):c[f]+=(-1)**i
 return {k:v for k,v in c.items()if v}
C7=sorted(set(f for g in gs for f in boundary(g)));C6=sorted(set(f for g in C7 for f in boundary(g)));i7={g:i for i,g in enumerate(C7)};i6={g:i for i,g in enumerate(C6)}
b8=matrix(ZZ,len(C7),len(gs),{(i7[f],j):v for j,g in enumerate(gs)for f,v in boundary(g).items()},sparse=True);b7=matrix(ZZ,len(C6),len(C7),{(i6[f],j):v for j,g in enumerate(C7)for f,v in boundary(g).items()},sparse=True);assert b7*b8==0
known=vector(ZZ,[co(3,g)for g in C7]);h=vector(QQ,[QQ(i*i+5)/13 for i in range(len(C6))]);rounded=vector(ZZ,[floor(x+QQ(1)/2)for x in h]);f=known+b7.T*h;corrected=known+b7.T*rounded
assert b8.T*f==b8.T*corrected
err=max(map(abs,f-corrected));norm=max(sum(map(abs,b7.column(i)))for i in range(len(C7)));assert err<=norm/2
# The new machine is actually callable; independent direct source-table interpreter.
p=Path('campaign-code/theory417/integral/adaptive_source_recorder_v1.py');spec=importlib.util.spec_from_file_location('review_adaptive',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
conditional={};tests=0
for cap in range(1,7):
 for bits in product([0,1],repeat=cap+2):
  machine=mod.execute(list(bits),cap);tau=next((i+1 for i in range(cap)if bits[i]),cap)
  assert machine['allocated']==[(tau,bits[tau]),(tau+1,bits[tau+1])]
  cp=machine['checkpoint'];state='start';head=0;tape={0:'L'}
  for j,b in enumerate(bits):tape[j+1+(j>=cap)]=str(b)
  tape[cap+1]='C';history=[];cost=0
  while state not in mod.HALT:
   sym=tape.get(head,'_');old=[state,sym];state,wr,step=mod.TABLE[state,sym];tape[head]=wr;head+=step;cost+=2*(5+len(history)-head)+4;history.append(old)
  assert cp==dict(state=state,head=head,work=[[i,v]for i,v in sorted(tape.items())],history=history,source_steps=len(history),recorder_steps=cost)
  key=(cap,tau,bits[:tau]);conditional.setdefault(key,Counter())[tuple(bits[tau:tau+2])]+=1;tests+=1
assert all(len(z)==4 and len(set(z.values()))==1 for z in conditional.values())
bits=[0]*12+[1,0];full=mod.execute(bits,12);part=mod.execute(bits,12,50);resume=mod.execute(bits,12,checkpoint=part['checkpoint']);assert resume['checkpoint']==full['checkpoint']
source_rows=json.load(open('campaign-code/theory417/integral/source-to-execution-v1.json'))['rows'];pins=[]
for r in source_rows:
 for pin in r['body_pins']:
  raw=Path(pin['path']).read_bytes();assert len(raw)==pin['bytes'] and hashlib.sha256(raw).hexdigest()==pin['sha256'];pins.append(pin)
out={'status':'PASS','rounding':{'new_seed':9271,'denominator':13,'cells':[len(C6),len(C7),len(gs)],'boundary_square_zero':True,'same_integral_coboundary':True,'actual_linf_error':str(err),'half_boundary_norm':str(QQ(norm)/2),'source_lifting_class_zero':'f=D+delta h, hence pi(f)=delta pi(h); choose g=0, no global lifting-volume assertion.'},'recorder':{'caps':list(range(1,7)),'exhaustive_prefixes':tests,'conditional_histories':len(conditional),'all_full_source_checkpoints_independently_equal':True,'conditional_equal_counts':True,'new_cap12_resume':True,'law_guard':'Conditional product law requires externally supplied iid fair infinite bits and stopping time in already read filtration. No physical clock inferred.'},'source_pins_verified':pins,'source_variance':'2610.02987 over subfield of R with actual integral coboundary; 2609.19560 field theorem replaced by direct integral free-bar calculation; 2609.30236 polar primitives and perfect cup use smooth proper curve over char0 DVR.'}
(D/'independent-source-adapters-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS source adapters',tests,flush=True)
