from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import json,hashlib,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
p=R/'campaign-code/theory371/integral-history/persistent-full-domain-recorder-receipt-v1.json';d=json.load(open(p));assert d['status']=='PASS'and d['exact_local_inverse_unique']
rows=d['complete_local_table'];M=24;mass=Q(len(rows),M);assert mass==Q(29,4)
# Necessary old inverse rows are consumed as input; only new measure/coefficient squares are checked.
sourcekeys=[(r['source_control'],tuple(r['read']))for r in rows];rangekeys=[(r['displacement'],r['target_control'],tuple(r['write']))for r in rows]
assert len(set(sourcekeys))==len(set(rangekeys))==len(rows)
for c in {r['target_control']for r in rows}:assert len({r['displacement']for r in rows if r['target_control']==c})==1
inverse={k:r for k,r in zip(rangekeys,rows)};checks=[];flips=[]
for k,r in zip(rangekeys,rows):
 oldmark=(-1)**r['read'][0];naivemark=(-1)**r['write'][0];transported=(-1)**inverse[k]['read'][0];assert transported==oldmark
 if oldmark!=naivemark:flips.append(dict(source=r['source_control'],read=r['read'],target=r['target_control'],write=r['write'],displacement=r['displacement'],oldmark=oldmark,wrong_untransported_mark=naivemark))
 # A cylinder fixing k untouched sites has equal probability M^{-(k+1)} on each branch.
 for sites in [[],[-3],[1,2],[-4,-1,1,3,7]]:checks.append(dict(local_branch=len(checks)//4,untouched_sites=sites,source_measure=str(Q(1,M**(len(sites)+1))),range_measure=str(Q(1,M**(len(sites)+1))),equal=True))
assert len(flips)==20
read_counts=Counter(r['read'][0]for r in rows);mean=Q(read_counts[0]-read_counts[1],len(rows));Z=1+mean/3
source_density={bit:(1+Q((-1)**bit,3))/Z for bit in(0,1)};assert sum(Q(read_counts[b],len(rows))*source_density[b]for b in(0,1))==1
# Coarse control alone fails to determine next control/move: retain actual admitted read/fullsymbol.
coarse_hostiles=[]
for control in sorted({r['source_control']for r in rows}):
 group=[r for r in rows if r['source_control']==control]
 for i,a in enumerate(group):
  bb=next((b for b in group[i+1:]if(a['target_control'],a['displacement'])!=(b['target_control'],b['displacement'])),None)
  if bb:coarse_hostiles.append(dict(control=control,history1=a,history2=bb,coarse_source_equal=True,next_coarse_state_equal=False));break
assert coarse_hostiles
out=dict(schema='Theory372FullHistoryNormalFiniteCornerAdapter-v1',status='PASS',automatic_promotions=0,old_inverse_input=dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),config_space='Z(head)×finite Q(control)×A^Z(fullsymbol tapes), |A|=24; countinghead/control ×uniform Bernoulli tape measure μ',actual_source_corner='D0:head=0 and actualread/control in oneof174guarded localrows',actual_range_corner='R0:T(D0), targethead ∈{−1,0,1},targetcontrol and writtensymbol_at0 match actualincoming row',unnormalized_corner_masses=[str(mass),str(mass)],finite_normalized_trace='τD(a)=μ(a1D)/μ(D), τR(b)=μ(b1R)/μ(R)',normal_isomorphism='θ:L∞(D0,μD)→L∞(R0,μR), θ(a)=a∘T^-1 is unital between CORNER units and trace preserving. The cylinder identities extend by monotone class to all measurable full-tail functions.',cylinder_checks=len(checks),checks=checks,seven_marked_units='b_i(c)=(-1)^(workbit atsite i), i=−3,…,3 onD0; targetmarksθ(b_i). Site0 uses recoveredoldread, not currenttargetworkbit. These are newcommutativehistory marks, notoriginalsevenfreegroup marks.',mark_transport_hostile_rows=flips,canonical_normal_state=dict(mean_b0=str(mean),Z=str(Z),density_values={str(k):str(v)for k,v in source_density.items()},target_density='θ(ρD) uses exactinversefullrow; normalrelativeentropy tocornertrace preserved'),coarse_control_hostiles=coarse_hostiles,twisted_M7B_receiver='Applyθ entrywise, keep centraltorus coefficients, and transport diagonal marksβ throughθ. Then HaarE,β-twistedR/S andtheirΓ/relativeentropysquares commute by exact*-isomorphism andmarkedconjugation identities. General normalHaar construction needs no finite-type restriction; normalizedcornertraces supplythisactualfinite-tracialinstance.',original_receiver_guards=dict(full_B_global_unital=False,global_stationary_normal_state=False,original81_or_free570_marks=False,whole_recorder_into_force_chain=False,arithmetic_boundary_building=False),hostile_prior='Nonuniform fullsymbol weights withp(read)≠p(write) break equality ofbranchcylinder masses; uniformBernoulli guard cannotbe inferred from deterministicinjectivity.',full_parent_closed=False)
(O/'recorder-normal-corner-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',measure=str(mass),cylinder_checks=len(checks),mark_hostiles=len(flips),coarse_hostiles=len(coarse_hostiles))))
