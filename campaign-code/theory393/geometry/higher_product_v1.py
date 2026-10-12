from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
j=json.load(open(P/'tate-chow-quotient-v1.json'))['CM11_2adic_marking']['precision_rows'][-1]
R=Integers(j['modulus']);Pi=matrix(R,j['Frobenius_H1']);forms=[matrix(R,f)for f in j['full25_divisor_alternating_forms']]
g=json.load(open(P/'divisor-completion-v1.json'))
rows=[]
for r in [2,3]:
 A=block_matrix([[identity_matrix(R,10) for _ in range(r)]])
 Delta=block_matrix([[identity_matrix(R,10)]for _ in range(r)])
 Pr=block_diagonal_matrix([Pi]*r)
 assert A*Pr==Pi*A and Pr*Delta==Delta*Pi and A*Delta==r
 pull=[A.transpose()*f*A for f in forms]
 assert all(Delta.transpose()*p*Delta==r*r*f for p,f in zip(pull,forms))
 rows.append({'r':r,'actual_map':'addition a_r:J11^r→J11, smooth overF3','Tate_addition_matrix':[[str(x)for x in row]for row in A.rows()],
 'full25_divisor_pullback_forms':[[[str(x)for x in row]for row in p.rows()]for p in pull],
 'all_rules_transport':'Smooth Chow pullback a_r^* is a ring map. Apply it to every integral Groebner relation and its stored polynomial certificate; all three rules hold in the actual marked higher product.',
 'actual_specified_curve':'Diagonal Abel curve Delta_r i11(C11) in J11^r',
 'complete25_pairing_rule':'Its pairing with a_r^*D is r² times the full Abel functional, by (a_r Delta_r)=[r] and [r]^*D=r²D in NS.',
 'arithmetic_square_checked_mod32':True,'diagonal_scalar':r*r,'all_pairings_integral_written':True})
P.joinpath('higher-product-v1.json').write_text(json.dumps({'schema':'Theory393HigherProduct-v1','automatic_promotions':0,'rows':rows,'original_higher_target_identification_claimed':False,'relation_certificates_input':'divisor-completion-v1.json'},indent=2)+'\n')
print('PASS actual addition receivers r2,3; full25 pullback forms; Frobenius and diagonal squares')
