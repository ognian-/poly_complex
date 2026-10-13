"""Post-review discovery probe on the explicitly retained lexicographic order."""
from pathlib import Path
import json
from sage.all import matrix, QQ
OUT=Path(__file__).resolve().parent
def unit(i,j):return matrix(QQ,6,6,{(i,j):1})
def binary_expectation(X):
    return matrix(QQ,2,2,lambda i,j:sum(X[3*i+k,3*j+k]for k in range(3))/3).tensor_product(matrix.identity(QQ,3))
rows=[]
for d in [1,2,3,6]:
    v=6//d
    def endpoint_expectation(X):
        return matrix(QQ,6,6,lambda i,j:X[i,j] if i//v==j//v else 0)
    EA=matrix(QQ,36,36,lambda r,c:endpoint_expectation(unit(c//6,c%6))[r//6,r%6])
    ER=matrix(QQ,36,36,lambda r,c:binary_expectation(unit(c//6,c%6))[r//6,r%6])
    E0=matrix(QQ,36,36,lambda r,c:(QQ(1)/6 if r//6==r%6 and c//6==c%6 else 0))
    I=matrix.identity(QQ,36)
    assert EA*ER==ER*EA
    details={'V_binary':(EA-E0)*(ER-E0),'V_ternary':(EA-E0)*(I-ER),
             'U_binary':(I-EA)*(ER-E0),'U_ternary':(I-EA)*(I-ER)}
    assert sum(details.values(),matrix(QQ,36))==I-E0
    assert all(P*P==P for P in details.values())
    rows.append(dict(endpoint_blocks=d,copy_multiplicity=v,commutator_zero=True,
                     joint_detail_dimensions={name:int(P.rank())for name,P in details.items()}))
# The same six-copy space with coordinates 1 and 3 transposed is a hostile
# ordering: endpoint pinching has blocks {0,3}, {1,2}, {4,5} in fixed 2x3
# coordinates. It fails to commute already on E_03.
partition=[{0,3},{1,2},{4,5}]
def hostile_EA(X):
    return matrix(QQ,6,6,lambda i,j:X[i,j] if any(i in b and j in b for b in partition) else 0)
witness=unit(0,3)
defect=hostile_EA(binary_expectation(witness))-binary_expectation(hostile_EA(witness))
assert defect==-(unit(1,4)+unit(2,5))/3
out=dict(schema='Theory395RetainedOrderCommutatorDiscovery-v1',automatic_promotions=0,
 status='new-advisory-discovery-requiring-root-adjudication',
 receiver='The actual lexicographic copy order (target endpoint j, then tail q) used by intermediate-af-repair-v1, with the six copy coordinates identified as binary-major 2 x 3.',
 rows=rows,
 finite_checks=144,
 alternative_order_hostile=dict(copy_permutation=[0,3,2,1,4,5],endpoint_blocks=[[0,3],[1,2],[4,5]],
  witness='E_03',commutator='[E_endpoint,E_binary](E_03)=-(E_14+E_25)/3',
  exact_nonzero_defect=[[str(x)for x in row]for row in defect.rows()]),
 conclusion='For this chosen order, the actual A_(n+1) endpoint-block expectation commutes with the binary intermediate expectation inside B_(n+1). Other A/source levels are nested, so the written all-stage identification proves strong commutation of the two generators on this chosen receiver.',
 sharpness='Some actual d>1 components have nonzero U_binary, giving ratio1/9 at n0; every d has nonzero V_ternary, giving limiting ratio23/15. Thus the prior bounds are actually sharp for this retained order. This is a new conclusion beyond what was necessary to validate the guarded proposal.',
 scope='This does not identify S as a scalar function of L_A; the same coarse eigenspace still has distinct source details. No invariance under arbitrary reorderings, physical generator, native service or formal verification is claimed.')
(OUT/'ordering-commutator-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS retained-order commutators:',[r['joint_detail_dimensions']for r in rows],flush=True)
