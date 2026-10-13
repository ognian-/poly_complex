"""Exact initialized nested Schur elimination and full-DPP partition repair.
Actual 81-vertex Work2 receiver; no native or geometric identification.
"""
from pathlib import Path
import json, hashlib
from sage.all import QQ,ZZ,matrix,vector,lcm,gcd,block_matrix
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent

def enc(a):return [[str(x) for x in row] for row in a.rows()]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def groups(merged,n=81):
 seen={i for g in merged for i in g};return merged+[[i] for i in range(n) if i not in seen]
def indicator(gs,n=81):
 J=matrix(QQ,n,len(gs))
 for j,g in enumerate(gs):
  for i in g:J[i,j]=1
 return J

def integer_columns(V):
 cols=[]
 for v in V.columns():
  w=(lcm([x.denominator() for x in v])*v).change_ring(ZZ)
  d=gcd(list(w));cols.append(w/d)
 return matrix(QQ,V.nrows(),len(cols),lambda i,j:cols[j][i])

def nested(L,fine,coarse,zs):
 n=L.nrows();J0,J1=indicator(coarse,n),indicator(fine,n)
 E0=J0*(J0.T*J0).inverse()*J0.T;E1=J1*(J1.T*J1).inverse()*J1.T
 if E1*E0!=E0:raise ValueError('partitions are not nested')
 U1=integer_columns(J1*(J0.T*J1).right_kernel().basis_matrix().T)
 U2=integer_columns(J1.T.right_kernel().basis_matrix().T)
 S=J0.augment(U1).augment(U2);G=S.T*S
 a,b,c=J0.ncols(),U1.ncols(),U2.ncols()
 assert b and c and S.rank()==n
 assert J0.T*U1==0 and J1.T*U2==0
 W=G.inverse()*S.T;T=W*L*S
 assert G*T==T.T*G
 # Choose all three initialized coordinate blocks explicitly; avoid accidental
 # cancellation of a hidden initial block on a legitimate changed partition.
 f=vector(QQ,[(j*7)%17-8 for j in range(a)]+[j+1 for j in range(b)]+[2*j+1 for j in range(c)])
 x0=S*f
 assert W*x0==f
 checks=[]
 for z in zs:
  K=z*matrix.identity(QQ,n)+T
  V=K[a+b:,a+b:];Ki=K[:a+b,:a+b]-K[:a+b,a+b:]*V.inverse()*K[a+b:,:a+b]
  fi=f[:a+b]-K[:a+b,a+b:]*V.inverse()*f[a+b:]
  H=Ki[a:,a:];Sc=Ki[:a,:a]-Ki[:a,a:]*H.inverse()*Ki[a:,:a]
  rhs=fi[:a]-Ki[:a,a:]*H.inverse()*fi[a:]
  D=K[a:,a:]
  Sd=K[:a,:a]-K[:a,a:]*D.inverse()*K[a:,:a]
  rd=f[:a]-K[:a,a:]*D.inverse()*f[a:]
  assert Sc==Sd and rhs==rd
  full=W*(z*matrix.identity(QQ,n)+L).solve_right(x0)
  assert Sc*full[:a]==rhs
  badfine=f[:a+b] # omit fine initial response, retain all operator terms
  badrhs=badfine[:a]-Ki[:a,a:]*H.inverse()*badfine[a:]
  badmiddle=fi[:a]
  checks.append(dict(z=str(z),operator_associative=True,both_initialized_RHS_associative=True,full81_solution_equal=True,dropping_fine_RHS_fails=bool(badrhs!=rhs),dropping_middle_RHS_fails=bool(badmiddle!=rhs)))
 direct=J0.augment(integer_columns(J0.T.right_kernel().basis_matrix().T))
 transition=direct.inverse()*S
 nested_index=abs(S.det());direct_index=abs(direct.det())
 assert transition.denominator()==1
 Ecomm=E0*L-L*E0
 return dict(fine_groups=fine,coarse_groups=coarse,dimensions=[a,b,c],retained_Gram=enc(G[a:,a:]),nested_lattice_index=str(nested_index),direct_lattice_index=str(direct_index),relative_lattice_index=str(nested_index/direct_index),nested_to_direct_integer=True,reverse_lattice_denominator=str(transition.inverse().denominator()),resolvents=checks,metric_commutator_rank=int(Ecomm.rank()),original_initial_state_retained=True,finite_LTI_only=True)

def dpp(L,B,merged,selected):
 gs=groups(merged);J=indicator(gs);K=J*(J.T*J).inverse()*J.T
 gram=K.matrix_from_rows_and_columns(selected,selected)
 if not gram.det():raise ValueError('selected sites are linearly dependent in source projection')
 Kc=K-K.matrix_from_columns(selected)*gram.inverse()*K.matrix_from_rows(selected)
 Is=matrix.diagonal(QQ,[int(i in selected) for i in range(81)])
 Kfull=Kc+Is;assert Kfull*Kfull==Kfull
 split=[];q=0
 for g in gs:
  hit=[i for i in g if i in selected]
  if hit and len(g)>1:
   q+=1;split.append(hit);split.append([i for i in g if i not in selected])
  else:split.append(g)
 W=indicator(split);E=W*(W.T*W).inverse()*W.T
 assert E*E==E and E==E.T and all(x>=0 for x in E.list())
 one=vector(QQ,[1]*81);assert E*one==one
 assert E*K==K and E*Kfull==Kfull
 assert K.augment(Kfull).rank()==E.rank()==len(gs)+q
 assert E*Kc==Kc
 defect=B*Kfull*one
 assert bool(defect)==bool(q)
 detail=matrix.identity(QQ,81)-E
 assert E*detail==0 and E+detail==matrix.identity(QQ,81)
 assert B*E+B*detail==B
 return dict(merged_clusters=merged,selected=selected,source_rank=int(K.rank()),Palm_rank=int(Kc.rank()),full_conditional_rank=int(Kfull.rank()),join_rank=int(E.rank()),rank_cost=q,original_and_full_ranges_retained=True,positive_constant_preserving=True,minimal_orthogonal_join=True,changed_partition=split,full_kernel_constant_defect_nonzero=bool(defect),join_metric_commutator_rank=int((E*L-L*E).rank()),retained_detail_rank=int(detail.rank()),boundary_reconstruction_exact=True,all85marks_preserved_by_projection_alone=False,ambient_marks_require_separate_retention=True)

def load():
 p=ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json';m=ROOT/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
 L=matrix(QQ,json.loads(p.read_bytes())['boundary_capacitance']);B=matrix(QQ,json.loads(m.read_bytes())['full_marked_comparison']['columns'])[:,:81]
 return L,B,[pin(p),pin(m)]

def main():
 L,B,pins=load();nc=[];dc=[]
 for f,c in [([[0,1]],[[0,1,2]]),([[0,1],[3,4]],[[0,1,2],[3,4,5]]),([[0,1,2]],[[0,1,2,3,4]])]:
  r=nested(L,groups(f),groups(c),(QQ(2),QQ(7)));nc.append(r);print('NESTED',r['dimensions'],r['nested_lattice_index'],r['direct_lattice_index'],flush=True)
 for gs,s in [([[0,1,2],[4,5]],[0]),([[0,1,2],[4,5]],[0,4]),([[0,1,2,3],[5,6,7]],[2,6]),([[0,1,2]],[4])]:
  r=dpp(L,B,gs,s);dc.append(r);print('DPP',r['source_rank'],r['join_rank'],r['rank_cost'],flush=True)
 hostile=[]
 for name,fn in [('nonnested',lambda:nested(L,groups([[0,1]]),groups([[0,2]]),(QQ(2),))),('singular-DPP',lambda:dpp(L,B,[[0,1,2]],[0,1]))]:
  try:fn()
  except ValueError as e:hostile.append(dict(name=name,rejected=str(e)))
  else:raise AssertionError('hostile accepted')
 out=dict(schema='Theory400NestedPartitionProbe-v2',automatic_promotions=0,inputs=pins,nested=nc,DPP=dc,hostile=hostile,native_composable=False,whole_parent_closed=False)
 p=OUT/'nested-partition-output-v2.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS initialized nested elimination, integral cost and positive full-DPP join')
if __name__=='__main__':main()
