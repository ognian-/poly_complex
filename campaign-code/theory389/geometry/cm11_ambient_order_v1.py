from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
s=Path('campaign-code/theory388/geometry/cm11_order_pairing_v1.py').read_text();exec(s.split("old=json.load")[0].split('P=Path(__file__).parent;t0=time.time();')[1])
d=json.load(open(P/'CM11-kernel-quotient-v1.json'));O=matrix(QQ,d['order_basis']);E=[uncoord(r)for r in O];gram=matrix(QQ,50,50,lambda i,j:mul(E[i],E[j])[0].trace());assert gram.denominator()==1
J=matrix(QQ,[coord(adj(e))*O.inverse()for e in E]);assert J.denominator()==1 and J**2==1
Sym=(J-1).change_ring(ZZ).left_kernel().basis_matrix()*O;S=matrix(QQ,[dcoord(uncoord(r))for r in Sym]);L=matrix(QQ,d['divisor_lattice_basis']);ratio=L*S.inverse();assert ratio.denominator()==1
out={'schema':'Theory389CM11AmbientOrderProbe-v1','automatic_promotions':0,'trace_definition':'Tr_Q(sqrt(-11))/Q Trd_D/Q(sqrt(-11))(ab) = Tr_Q(zeta11)/Q coefficient_pi0(ab)','trace_discriminant':str(gram.det()),'trace_discriminant_factorization':str(factor(abs(gram.det()))),'symmetric_order_lattice_basis':[[str(x)for x in r]for r in S],'norm_divisor_lattice_in_symmetric_order_index':str(abs(ratio.det())),'trace_gram':[list(map(int,r))for r in gram],'symmetric_dimension':S.nrows(),'maximality_not_automatic':'Comparelocalmaximal-order discriminants using actualdivision invariants before claimingfullendomorphisms.'}
(P/'CM11-ambient-order-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n');print({k:out[k]for k in ['trace_discriminant_factorization','norm_divisor_lattice_in_symmetric_order_index','symmetric_dimension']})
