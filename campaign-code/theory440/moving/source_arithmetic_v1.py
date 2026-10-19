"""Actual line phase permutation and integral source coefficient characters."""
from pathlib import Path
import json
from sage.all import *
H=Path(__file__).resolve().parent
R=H.parents[2]
labels=[(a,b) for a in range(8) for b in range(8)];index={x:i for i,x in enumerate(labels)}
Q=matrix(ZZ,64,lambda i,j:-6 if i==j else int(labels[i][0]==labels[j][0] or labels[i][1]==labels[j][1]))
def cosine(k):return [1,0,-1,0][k%4]
F=matrix(QQ,[[QQ(cosine(a+b-j))/2 for j in (0,1)] for a,b in labels])
chi2={1:1,3:-1,5:-1,7:1};chiminus2={1:1,3:1,5:-1,7:-1}
source=json.loads((H/'source-line-lattice-output-v1.json').read_text())
inherited=json.loads((R/'campaign-code/theory438/moving/deck-output-v1.json').read_text())['arithmetic_actions']
integer_F=matrix(ZZ,64,2)
for j,entry in enumerate(source['actual_integer_representatives']):
    assert entry['D_coordinates']==(['16','0'] if j==0 else ['0','16'])
    for row in entry['integer_lines']:integer_F[index[tuple(row['line'])],j]=row['coefficient']
assert Q*integer_F==Q*F
records=[]
for k in (1,3,5,7):
    assert inherited[str(k)]['v1_v2_action']==[[chi2[k],0],[0,chiminus2[k]]]
    perm=matrix(ZZ,64,64)
    for j,(a,b) in enumerate(labels):perm[index[(k*a%8,k*b%8)],j]=1
    assert perm.transpose()*Q*perm==Q
    sign=1 if k%4==1 else -1;action=diagonal_matrix(ZZ,[1,sign])
    assert Q*perm*F==Q*F*action
    assert Q*perm*integer_F==Q*integer_F*action
    assert chi2[k]*sign==chiminus2[k] and chiminus2[k]*sign==chi2[k]
    records.append(dict(k=k,F_class_action=[list(map(int,row)) for row in action.rows()],
        target_v1_character=chi2[k],target_v2_character=chiminus2[k],
        integral_v1_source_coefficients=[chi2[k],chiminus2[k]],
        integral_v2_source_coefficients=[chiminus2[k],chi2[k]],
        actual_integer_line_representatives_compared=True))
out=dict(schema='Theory440IntegralSourceArithmeticCharacters-v1',status='PASS-ADVISORY',
    field='Retained native branch field F and F(zeta8); original target geometric conjugation convention',
    records=records,coefficient_definition='n_j=-pr_*(Gamma*delta cup F_j)',
    individual_divisor_or_Chow_descent_claimed=False,
    forbidden_inference='F0 invariant divisor class does not by itself provide a descended individual cycle; neither zero exceptional coefficients nor integral Lefschetz descent supplies this.',
    automatic_promotions=0)
(H/'source-arithmetic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS-ADVISORY',actual_arithmetic_actions=4,source_coefficient_characters=['chi2','chi(-2)'])))
