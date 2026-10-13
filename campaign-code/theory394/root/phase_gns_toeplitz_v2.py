"""Trace components and vacuum/partial-trace adapters on actual tagged paths."""
from pathlib import Path
from collections import defaultdict
from itertools import product
import sys,json
from sage.all import QQ,matrix
D=Path(__file__).parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory393/root'))
from phase_prefix_inclusions_v1 import stage,ros,mass,lam,base,L
def key(p):return(p['degree'],p['start'],p['blue'],p['red'])
def main():
 old,groups=stage(0);weights=defaultdict(lambda:0)
 for p in old:weights[p['end'][0][1],p['end'][1][1]]+=p['weight']
 assert len(weights)==9 and sum(weights.values())==1 and all(v>0 for v in weights.values())
 blocks=json.loads((R/'campaign-code/theory393/root/experiments/phase-af-quasibasis-v1.json').read_bytes())['three_step_blocks'];rates=[]
 for b in blocks:
  A=matrix(QQ,b['three_step_adjacency']);assert A.rank()==1 and A*A==6*A and all(x>0 for x in A.list())
  rates.append(dict(phase=b['phase'],vertices=b['vertices'],rank=1,Perron_root=6,normalized_incidence_projection=[[str(x)for x in row]for row in A/6]))
 density=[lam[0]**(-a)*lam[1]**(-b) for a,b in base]
 invmass=sum(p['weight']/density[base.index(p['degree'])] for p in old)
 traceweights=defaultdict(lambda:0)
 for p in old:traceweights[p['end'][0][1],p['end'][1][1]]+=p['weight']/density[base.index(p['degree'])]/invmass
 assert sum(traceweights.values())==1
 nontracial=next((i,j)for ids in groups.values()for i in ids for j in ids if old[i]['weight']!=old[j]['weight'])
 modular_ratios=sorted(set(str(x/y)for x in density for y in density))
 rows=[]
 for k in [0,1]:
  pp,gg=stage(k);qq,hh=stage(k+1);ix={key(p):i for i,p in enumerate(pp)};parents=[];tails=[];probs=[]
  def den(p,level):return density[base.index((p['degree'][0]-level,p['degree'][1]-level))]
  assert sum(p['weight']/den(p,k)for p in pp)==invmass
  assert sum(p['weight']/den(p,k+1)for p in qq)==invmass
  for ids in gg.values():assert len({p['weight']/den(p,k) for p in [pp[i]for i in ids]})==1
  for ids in hh.values():assert len({p['weight']/den(p,k+1) for p in [qq[i]for i in ids]})==1
  for p in qq:
   a,b=p['degree'];parent=ix[((a-1,b-1),p['start'],p['blue'][:-1],p['red'][:-1])];parents.append(parent);tails.append((p['blue'][-1],p['red'][-1]));probs.append(p['weight']/pp[parent]['weight'])
  children=defaultdict(list)
  for j,i in enumerate(parents):children[i].append(j)
  assert all(sum(probs[j]for j in js)==1 for js in children.values())
  checks=0;kept=0
  for end,ids in hh.items():
   for a,b in product(ids,repeat=2):
    i,j=parents[a],parents[b];survives=tails[a]==tails[b]and pp[i]['end']==pp[j]['end']
    if survives:
     assert probs[a]==probs[b]and qq[a]['grade']-qq[b]['grade']==pp[i]['grade']-pp[j]['grade'];kept+=1
     assert qq[a]['weight']/qq[b]['weight']==pp[i]['weight']/pp[j]['weight']
    # Trace of the pulled-back off-diagonal is zero; diagonal weight exact.
    if a==b:assert survives and probs[a]*pp[i]['weight']==qq[a]['weight']
    checks+=1
  # Actual vacuum matrix units use prefix+vacuum, so unlike mixed monomials
  # all unequal finite words are orthogonal, including strict prefixes.
  assert len({(p['start'],p['blue'],p['red'])for p in pp})==len(pp)
  strict=next((i,j)for i,p in enumerate(pp)for j,q in enumerate(pp)if p['start']==q['start']and len(p['blue'])+len(p['red'])<len(q['blue'])+len(q['red'])and q['blue'][:len(p['blue'])]==p['blue']and q['red'][:len(p['red'])]==p['red']) if k==0 else None
  rows.append(dict(stage=k,paths=len(pp),next_paths=len(qq),all_endpoint_matrixunit_checks=checks,surviving_partial_trace_units=kept,unital_left_inverse=True,PF_state_preserving=True,relative_grade_intertwining=True,strict_prefix_vacuum_orthogonality_witness=list(strict)if strict else None,finite_Toeplitz_corner_rank=len(pp),next_corner_rank=len(qq),same_Fock_unit_not_preserved=len(pp)!=len(qq)))
 out=dict(schema='Theory394PhaseGNSToeplitz-v2',automatic_promotions=0,central_state_weights={str(k):str(v)for k,v in sorted(weights.items())},scalar_field='Q(a,b), a^3=2, b^3=3, positive real branches',density_base_degrees=base,density_eigenvalues=list(map(str,density)),density_normalizer=str(invmass),reference_trace_central_weights={str(k):str(v)for k,v in sorted(traceweights.items())},nontracial_matrixunit_witness=list(nontracial),witness_PF_weights=[str(old[i]['weight'])for i in nontracial],modular_ratios=modular_ratios,three_step_mixing=rates,rows=rows,GNS='Direct sum of nine hyperfinite II1 factors. Each three-step positive rank1 incidence has unique normalized trace; growing6-fold multiplicity makes minimal projection traces tend to zero. The actual PF state has a bounded invertible finite-spectrum density with respect to the displayed reference trace, so its GNS closure has the same nine finite factors.',modular='The PF state is NOT tracial: mixed base degrees have different weights within the same endpoint matrix block. Put D=sum_tag a^(-base_blue)b^(-base_red) p_tag in the initial AF stage and c=phi(D^-1). Then tau(x)=phi(D^-1 x)/c is a faithful trace and phi(x)=tau(cD x). The modular group is sigma_t(x)=D^(it)x D^(-it); on an endpoint matrix unit its multiplier is (weight_mu/weight_nu)^(it). Balanced tails preserve this ratio.',finite_vacuum_adapter='In the faithful finite-path Toeplitz-Fock representation, theta_mu,nu=L_mu Q_end L_nu^* (with product vacuum Q for the two colours) are actual compact matrix units. They realize each tagged finite stage as a finite corner and intertwine relative-grade pinching. Their units change with stage, so this is not a compatible unital AF-to-graph embedding.',partial_trace='For a next-stage matrix unit e_(mu e),(nu f), return zero unless e=f and old endpoints agree, otherwise return [PFweight(mu e)/PFweight(mu)] e_mu,nu. These are positive weighted partial traces, unital left inverses to balanced-tail embeddings, state preserving and grade intertwining.',guards=['The nine-factor GNS statement uses the declared nontracial tagged AF PF state with explicitly supplied bounded density, not a graph KMS state or physical law.','The finite vacuum adapter lives in Toeplitz-Fock compacts; graph Cuntz quotient kills the vacuum projections.','The finite corners and completely positive downward maps do not identify the two expectations or evade index5 versus graph no-finite-quasi-basis.','Original recorder cup/metric, full-generator and physical adapters remain separate.'])
 (D/'experiments/phase-gns-toeplitz-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('nontracial witness',nontracial,'modular ratios',len(modular_ratios),'stages',[(r['paths'],r['next_paths'])for r in rows],flush=True)
if __name__=='__main__':main()
