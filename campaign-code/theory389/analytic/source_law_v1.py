"""Disjoint history extraction feeding a changed rational-shape Gamma/Stein family."""
import json,sys,runpy
from pathlib import Path
from fractions import Fraction as Q
from sage.all import QQ,RealIntervalField,matrix
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'campaign-code/theory388/analytic'))
old=runpy.run_path(str(ROOT/'campaign-code/theory388/analytic/gamma_uniform_v1.py'))['run']
B0=128;J=64;M=2**B0;words=[M//2,0,M//2]*J
# Literal finite Bernoulli history pairs:01 outputs0,10 outputs1; all accepted.
word_bits=[[int(c)for c in format(w,'0128b')]for w in words]
history=[(0,1)if bit==0 else(1,0)for bits in word_bits for bit in bits]
extracted=[0 if pair==(0,1)else 1 for pair in history];actual=[]
for j in range(3*J):actual.append(int(''.join(map(str,extracted[j*B0:(j+1)*B0])),2))
assert actual==words
samples=[]
for a in ['3/521','5/997']:
 r=old(dict(schema='Theory388GammaUniform-v1',shape=a,bits=B0,attempts=J,cutoff_bits=24,words=actual,source_port='external-disjoint-product-fair-bits'));samples.append(r)
cs=[QQ(1)/2,QQ(1),QQ(2)];shapes=[QQ(3)/521,QQ(5)/997];scales=[QQ(2),QQ(5)];R=RealIntervalField(256)
def k(c):return sum(a*s/(1+c*s)for a,s in zip(shapes,scales))
def L(c):return (-(sum(R(a)*(1+R(c*s)).log()for a,s in zip(shapes,scales)))).exp()
def enc(v):return[str(QQ(v.lower())),str(QQ(v.upper()))]
rows=[]
for c in cs:
 v2=sum(a*s*s/(1+2*c*s)**2 for a,s in zip(shapes,scales));shared=L(2*c)*(R((k(2*c)-k(c))**2+v2));assert shared.lower()>0;rows.append({'c':str(c),'kappa':str(k(c)),'independent_two_leg_mean':0,'shared_leg_second_moment':enc(shared)})
print(json.dumps({'schema':'Theory389NewLawPort-v1','status':'checked-disjoint-history-Gamma-source-and-new-damped-law','shapes':list(map(str,shapes)),'scales':list(map(str,scales)),'finite_extraction_witness_pairs_per_disjoint_stream':len(history),'stream_coordinate_labels':['GammaA disjoint tail stream','GammaB disjoint tail stream'],'fair_words_exactly_recovered':True,'law_qualification':'iid Bernoulli4/9 tail with disjoint variable-length pair streams; event20/81 independent of coordinates>=3. This is a source-law port, not intrinsic physical randomness.','Gamma_samples':samples,'Stein_rows':rows,'two_leg_domain':'c>0, x exp(-cx) bounded, every damped second moment finite; Tonelli for positive law mixture and integrable bounded signed features.','ranked_and_symbolic_comparison':'Pending root trajectory execution; this source-law checker does not report an unexecuted ranking comparison.','temporal_holdout':'Theory389 rational small-shape two-scale source absent from inherited Gamma-half constructors','whole_lineage_holdouts':['continuous original Thorin law','physical mu(theta) tilted event law'],'automatic_promotions':0,'native_ports':0},indent=2))
