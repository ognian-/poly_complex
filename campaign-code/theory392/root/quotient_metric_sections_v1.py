"""Quotient-induced versus split-compatible metrics on actual gasket chain maps."""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix,vector
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).with_name('experiments')
sys.path.insert(0,str(ROOT/'campaign-code/theory389/root'))
from chain_composition_service_v1 import execute as raw

def enc(A):return [[str(x) for x in r] for r in A.rows()]
def source(n):return json.loads((ROOT/f'campaign-code/theory391/root/experiments/positive-{n}-input-v1.json').read_text())
def solve(z):
 r=raw(dict(z,schema='ChainCompositionCorrectionInput-v1'));p=matrix(QQ,z['projection']);T=matrix(QQ,z['feasible_section']);n,m=T.dimensions();W=matrix(QQ,r['kernel_basis']);N=matrix(QQ,r['homogeneous_coordinate_basis']);Es=[]
 for a,j in r['graded_variables']:
  E=matrix(QQ,n,m);E.set_column(j,W.column(a));Es.append(E)
 Zs=[sum((c*E for c,E in zip(col,Es)),matrix(QQ,n,m)) for col in N.columns()]
 H=matrix(QQ,r['tangent_gram']);b=vector(QQ,r['tangent_pairings']);forced=[(i,j) for i in range(n) for j in range(m) if z['degrees'][i]==z['small_degrees'][j]==0 and p[j,i]!=1]
 F=matrix(QQ,len(forced),len(Zs),lambda a,j:Zs[j][forced[a]]);v=vector(QQ,[-T[i,j] for i,j in forced]);x0=F.solve_right(v);K=F.right_kernel().basis_matrix().transpose();Hr=K.transpose()*H*K;br=K.transpose()*(H*x0+b);x=x0-K*Hr.solve_right(br)
 S=T+sum((c*Z for c,Z in zip(x,Zs)),matrix(QQ,n,m));assert p*S==matrix.identity(QQ,m) and matrix(QQ,z['boundary'])*S==S*matrix(QQ,z['small_boundary']);positive=all(S[i,j]>=0 for i in range(n) for j in range(m) if z['degrees'][i]==z['small_degrees'][j]==0)
 assert positive,'Needs further cone solve';assert K.transpose()*(H*x+b)==0
 return S,dict(tangent=r['tangent_dimension'],reduced_tangent=K.ncols(),positive=True,section=enc(S))
def quotient(p,G):return (p*G.inverse()*p.transpose()).inverse()
def splitmetric(z,H):
 p=matrix(QQ,z['projection']);T=matrix(QQ,z['feasible_section']);W=p.right_kernel().basis_matrix().transpose();V=T.augment(W);G=V.inverse().transpose()*matrix.block_diagonal(H,matrix.identity(QQ,W.ncols()))*V.inverse();assert quotient(p,G)==H;return G

def main():
 a,b,c=[source(n) for n in ['a','b','c']];pa,pb,pc=[matrix(QQ,z['projection']) for z in [a,b,c]];Ta,Tb,Tc=[matrix(QQ,z['feasible_section']) for z in [a,b,c]];rows=[]
 for mode in ['finest-shear-quotients','nested-chain-split']:
  if mode=='finest-shear-quotients':Gb=matrix(QQ,b['metric']);Ga=quotient(pb,Gb);Gc=quotient(pa,Ga)
  else:Gc=splitmetric(c,matrix.identity(QQ,1));Ga=splitmetric(a,Gc);Gb=splitmetric(b,Ga)
  cases={
   'a':dict(a,metric=enc(Ga)),'b':dict(b,metric=enc(Gb)),'c':dict(c,metric=enc(Gc)),
   'ba':dict(b,metric=enc(Gb),small_degrees=a['small_degrees'],small_boundary=a['small_boundary'],projection=enc(pa*pb),feasible_section=enc(Tb*Ta)),
   'ac':dict(a,metric=enc(Ga),small_degrees=[0],small_boundary=[['0']],projection=enc(pc*pa),feasible_section=enc(Ta*Tc)),
   'bac':dict(b,metric=enc(Gb),small_degrees=[0],small_boundary=[['0']],projection=enc(pc*pa*pb),feasible_section=enc(Tb*Ta*Tc))}
  sections={};details={}
  for name,z in cases.items():
   sections[name],details[name]=solve(z);print(mode,name,'solved',flush=True)
  S=sections;Kab=S['b']*S['a']-S['ba'];Kac=S['a']*S['c']-S['ac'];Kabc=S['b']*S['a']*S['c']-S['bac']
  # General Hilbert minimum-norm sections compose under quotient metrics;
  # the chain constraint/positive cone may prevent that argument applying.
  hilbert={name:matrix(QQ,z['metric']).inverse()*matrix(QQ,z['projection']).transpose()*quotient(matrix(QQ,z['projection']),matrix(QQ,z['metric'])) for name,z in cases.items()}
  assert hilbert['b']*hilbert['a']==hilbert['ba'] and hilbert['a']*hilbert['c']==hilbert['ac']
  defects={name:int((matrix(QQ,z['boundary'])*hilbert[name]-hilbert[name]*matrix(QQ,z['small_boundary'])).rank()) for name,z in cases.items()}
  ranks=[int(K.rank()) for K in [Kab,Kac,Kabc]]
  if mode=='nested-chain-split':assert ranks==[0,0,0] and all(v==0 for v in defects.values()) and S['a']==Ta and S['b']==Tb and S['c']==Tc
  rows.append(dict(mode=mode,metrics={'G0':enc(Gc),'G1':enc(Ga),'G2':enc(Gb)},cases=details,composition_defect_ranks=ranks,hilbert_section_chain_defect_ranks=defects,hilbert_sections_compose=True,positive_chain_sections_compose=not any(ranks)))
 out=dict(schema='Theory392QuotientMetricSections-v1',automatic_promotions=0,receiver='Actual retained Theory180 successive gasket C2->C1->C0->point, all graph cycles retained',rows=rows,guard='Quotient metrics alone compose unconstrained Hilbert sections; actual chain/positive constraints are additional. The compatible metric is a retained constructed choice, not canonical or the original metric.')
 (OUT/'quotient-metric-sections-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['mode'],r['composition_defect_ranks'],r['hilbert_section_chain_defect_ranks']) for r in rows],flush=True)
if __name__=='__main__':main()
