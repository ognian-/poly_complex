from sage.all import *
import json
from pathlib import Path
P=Path(__file__).parent;D=json.load(open(P/'k3-integral-tensor-candidate-v1.json'));K=matrix(QQ,D['invariant_basis']);J1=matrix(QQ,D['source_C1_pairing']);J2=matrix(QQ,D['source_C2_pairing']);R=-matrix(QQ,D['source_C2_deck']).inverse();g=identity_matrix(QQ,20).tensor_product(R)
# row coordinates of residual g on invariant tensor
A=K.solve_left(g*K.transpose()).transpose() if False else K.transpose().solve_right(g*K.transpose())
assert K.transpose()*A==g*K.transpose();B=(A*A-A+1).right_kernel_matrix();G=B*matrix(QQ,D['invariant_Gram'])*B.transpose()/6
print('dim',G.nrows(),'det',G.det(),'diag',G.diagonal(),flush=True)
Q=QuadraticForm(QQ,G);print([n for n in dir(Q)if 'isometr' in n or 'equiv' in n],flush=True)
print('signature',Q.signature_vector(),'disc',G.det(),flush=True)
W=diagonal_matrix(QQ,[1,1,-1,-1,-1,-1,-1,-1]);T=QuadraticForm(QQ,W)
print('equal',Q.is_rationally_isometric(T),flush=True)
print('hasse',[(p,Q.hasse_invariant(p),T.hasse_invariant(p))for p in(2,3,5,7)],flush=True)
out=dict(schema='Theory384K3QuadraticTarget-v1',residual_action=[list(r)for r in A.rows()],Phi6_basis=[list(r)for r in B.rows()],Phi6_Gram_over6=[[str(x)for x in r]for r in G.rows()],signature=list(Q.signature_vector()),dimension=G.nrows(),determinant=str(G.det()),isometric_to_source_quadratic_locus=bool(Q.is_rationally_isometric(T)),hasse=[dict(prime=p,actual=int(Q.hasse_invariant(p)),target=int(T.hasse_invariant(p)))for p in(2,3,5,7)],actual_marking_proof_required=True,automatic_promotions=0)
(P/'k3-quadratic-target-v1.json').write_text(json.dumps(out,indent=2,default=str))
