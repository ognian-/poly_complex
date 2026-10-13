"""Independent additive review and marked trace-pairing comparison, Theory397."""
from pathlib import Path
from itertools import product,combinations
import json,hashlib
from sage.all import GF,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def enc(m):return [[int(x) for x in row] for row in m.rows()]
def main():
 inputs=['campaign-code/theory397/continuity-review/sl2-pf-modular-quotient-proof-v1.md','campaign-code/theory397/continuity-review/sl2-pf-modular-quotient-v1.json','campaign-code/theory397/continuity-review/sl2_pf_quotient_v1.py','campaign-code/theory397/root/faithful-af-action-v1.json','campaign-code/theory397/review-integral-root/quotient-cup-action-v1.json','campaign-code/theory397/root/sl2-bockstein-v1.json','campaign-code/theory397/review-integral-root/review_pf_modular_v2.py']
 receipt=json.loads((R/inputs[1]).read_bytes());actual=json.loads((R/inputs[3]).read_bytes());arith=json.loads((R/inputs[4]).read_bytes());F=GF(5)
 group=[matrix(F,2,2,x) for x in product(range(5),repeat=4) if (x[0]*x[3]-x[1]*x[2])%5==1]
 keys=[tuple(map(int,g.list())) for g in group];ix={g:i for i,g in enumerate(keys)}
 assert len(group)==120 and [list(g) for g in keys]==receipt['all_group_elements']
 H=matrix(F,[[1,0],[0,-1]]);E=matrix(F,[[0,1],[0,0]]);FF=matrix(F,[[0,0],[1,0]]);basis=[H,E,FF]
 coordinate=lambda z:vector(F,[z[0,0],z[0,1],z[1,0]])
 q=matrix(F,[coordinate(g*H*g.inverse()) for g in group]+[vector(F,[0,0,0])]*96).transpose()
 assert q==matrix(F,receipt['quotient_matrix']) and q.rank()==3 and q.ncols()-q.rank()==213
 J=matrix(F,[[2,0,0],[0,0,1],[0,1,0]])
 assert J==matrix(F,[[ (x*y).trace() for y in basis] for x in basis]) and J.det()!=0
 K=matrix(F,[[0,0,-1],[-2,0,0],[0,2,0]])
 q1=J*q;q2=K.transpose()*q1;assert q1.rank()==q2.rank()==3
 pairs=list(combinations(range(3),2));rows=[];bykey={tuple(z['g']):z for z in arith['rows']}
 def adjoint(g):return matrix(F,[coordinate(g*x*g.inverse()) for x in basis]).transpose()
 def exterior(M):return matrix(F,[[M[i,k]*M[j,l]-M[i,l]*M[j,k] for k,l in pairs] for i,j in pairs])
 def perm(g):return [ix[tuple(map(int,(g*h).list()))] for h in group]+list(range(120,216))
 for g,key in zip(group,keys):
  Ad=adjoint(g);ph=perm(g)
  assert Ad==matrix(F,bykey[key]['conjugation_pullback_on_basis_rows'])
  assert q.matrix_from_columns(ph)==Ad*q
  # C_g^* has ROWS Ad_g in the literal function basis, hence the left
  # action C_(g^-1)^* has coefficient-column matrix Ad_(g^-1)^T.
  L1=adjoint(g.inverse()).transpose();L2=exterior(adjoint(g.inverse())).transpose()
  assert Ad.transpose()*J*Ad==J and J*Ad==L1*J
  assert K.transpose()*L1==L2*K.transpose()
  assert q1.matrix_from_columns(ph)==L1*q1 and q2.matrix_from_columns(ph)==L2*q2
  rows.append(dict(g=list(key),adjoint=enc(Ad),H1_left_action=enc(L1),cup_image_left_action=enc(L2),all_marked_intertwiners=True))
 A=matrix(F,[[1,2],[0,1]]);B=matrix(F,[[1,0],[2,1]])
 block=next(r for r in actual['finite_receipts'] if r['prime']==5)
 assert perm(A)==block['leftA_permutation'] and perm(B)==block['leftB_permutation']
 # Independent exact generator-closure and Jordan calculations.
 seen={tuple(map(int,matrix.identity(F,2).list()))};queue=list(seen)
 while queue:
  g=matrix(F,2,2,queue.pop())
  for s in (A,B):
   k=tuple(map(int,(s*g).list()))
   if k not in seen:seen.add(k);queue.append(k)
 assert len(seen)==120
 PA=matrix(F,216,216,{(j,i):1 for i,j in enumerate(perm(A))},sparse=True);N=PA-matrix.identity(F,216)
 sranks=[int((N**k).rank()) for k in range(1,6)];assert sranks==[96,72,48,24,0]
 At=adjoint(A);Nt=At-matrix.identity(F,3);tranks=[int((Nt**k).rank()) for k in range(1,4)];assert tranks==[2,1,0] and At==matrix(F,receipt['root_A_adjoint'])
 section=matrix(F,receipt['positive_nonequivariant_section']['matrix']);assert q*section==1 and (PA*section-section*At).rank()==3
 # The restricted kernel type is a useful exact partial extension datum;
 # it does not compute the full SL2(F5) extension class.
 kb=q.right_kernel_matrix();kerN=matrix(F,[kb.row_space().coordinate_vector(N*v) for v in kb.rows()]).transpose()
 assert kb.transpose()*kerN==N*kb.transpose()
 kranks=[int((kerN**k).rank()) for k in range(1,6)];assert kranks==[93,69,46,23,0]
 # The unit of the diagonal permutation algebra dies modulo5. No ordered
 # state or positive CP map is thereby transported to this modular quotient.
 assert q*vector(F,[1]*216)==0
 out=dict(schema='Theory397IndependentPFModularReviewAddendum-v2',status='PASS with exact marked comparison supplied',automatic_promotions=0,root_adoption_required=True,
  inputs=[pin(p) for p in inputs],unmodified_v1_review=pin('campaign-code/theory397/review-integral-root/advisory-packet-v1.json'),
  actual_source_dimension=216,quotient_rank=3,kernel_dimension=213,literal_generator_permutations_checked=2,generated_group_order=120,
  all120_equivariance_and_marked_comparisons=True,trace_pairing_matrix=enc(J),H1_quotient_matrix=enc(q1),cup_Bockstein_quotient_matrix=enc(q2),rows=rows,
  exact_marking=['H maps to2a','E maps toc','F maps tob'],variance='Source and sl2 use left actions. Arithmetic H1 uses the left action C_(g^-1)^*: coefficient-column matrix Ad_(g^-1)^T, rather than the contravariant C_g^* row convention. The cup image uses the corresponding exterior-square coefficient action.',
  proof='The trace pairing satisfies J Ad_g=Ad_(g^-1)^T J and is nondegenerate modulo5 since detJ=-2. Thus Jq is a literal equivariant quotient onto the existing H1 basis. With beta basis-row matrix K, K^T Jq is the corresponding quotient onto the existing cup/Bockstein image. Every identity is checked for all120 elements against the saved arithmetic action.',
  no_equivariant_section=True,source_C5_nilpotent_ranks=sranks,target_C5_nilpotent_ranks=tranks,source_C5_Jordan={'5':24,'1':96},target_C5_Jordan={'3':1},kernel_C5_nilpotent_ranks=kranks,kernel_C5_Jordan={'5':23,'2':1,'1':96},
  non_splitting_proof='A splitting would make J3 a direct summand of24J5+96J1 after restriction toC5. Uniqueness of nilpotent Jordan block multiplicities rules this out. The same holds for H1 and the cup image after the explicit invertible marked comparisons. A nonequivariant section remains valid and its intertwining defect has rank3.',
  coefficient_and_state_guards=['This is reduction modulo5 of the actual integral diagonal permutation lattice; it is not a C-linear map from the PF operator algebra.', 'F5 has no compatible ordered positivity or complex PF state. The original permutations are complex CP automorphisms, but their modular quotient is not therefore a CP channel.', 'The modular quotient kills the all-ones unit. The literal characteristic-zero H output has eigenvalues1,-1, so this displayed orbit prescription itself would not be a positive map on diagonal positive basis vectors.', 'Averaging a section by1/120 is invalid in F5; the result does not exclude a different lattice or characteristic-zero construction.'],
  completed_local_producer='Marked modular comparison to arithmetic H1 and its three-dimensional cup/Bockstein image is now exact, not merely a shared Jordan type.',
  remaining=['Full22/31 equivariant cellular chain map','Action and comparison on the other nine arithmetic H2 directions','Full SL2(F5) extension class of the213-dimensional kernel; only its C5 Jordan type is added here','Original PF state/positive channel, ordered filtration, physical/geometric/native and analytic-domain adapters'],
  affected_tests=[4,73,74],whole_parent_closed=False,new_service=False,new_native_rule=False,paper_execution_credit=0,additional_review_effort_estimate_units=2)
 (D/'review-addendum-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS independent216->sl2 quotient, no-section and all120 marked H1/cup intertwiners; kernel C5 type23J5+J2+96J1',flush=True)
if __name__=='__main__':main()
