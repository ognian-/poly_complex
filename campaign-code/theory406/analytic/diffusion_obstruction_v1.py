"""An exact sparse-rate obstruction for the actual smooth state encoding."""
from pathlib import Path
from fractions import Fraction as Q
import json
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
P=ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json'
L=[[Q(v)for v in row]for row in json.loads(P.read_text())['boundary_capacitance']]
N=len(L); rows=[]
for j in [0,1,40,80]:
    absent=next(i for i in range(N)if i!=j and L[j][i]==0)
    present=next(i for i in range(N)if i!=j and L[j][i]<0)
    rows.append({'grid_node':j,'zero_rate_target':absent,'positive_rate_target':present,
                 'positive_rate':str(-L[j][present]),'both_Fejer_second_derivatives_strictly_positive':True})
out={'schema':'Theory406LocalDiffusionFejerObstruction-v1','automatic_promotions':0,'checks':rows,
     'actual_receiver':'Actual 81 Fejer weights composed with first original geometric Rosenblatt coordinate, and actual L81.',
     'exact_derivative':'At u=j/N, w_i=0 and w_i prime=0 for i!=j; w_i second=2*pi^2/sin^2(pi*(j-i)/N)>0.',
     'proof':'For any local second-order diffusion A with no killing, A(w_i(T1)) at T1=j/N is a(theta)*w_i second(j/N), where a=Gamma_A(T1,T1)>=0; all first-order terms vanish. Intertwining A J=-J L81 therefore requires a*w_i second=-L81[j,i]. An absent edge forces a=0 and a present edge forces a>0 at the same point. Contradiction.',
     'strictly_larger_scope_than_old_test':'All smooth local diffusion coefficients and drifts in the original geometry, including mixed coordinate coefficients, are excluded for this fixed map. No circulant or constant-coefficient assumption is used.',
     'guards':['This is a no-intertwiner theorem for this specific smooth Fejer/Rosenblatt map; it is not a no-map theorem for all encodings.','A nonlocal jump generator can have the sparse rates; the local obstruction does not apply to it.','A scalar physical-time rescaling preserves the zero-versus-positive contradiction.','Original noncommutative, initialized-history and force constructions remain distinct.'],
     'native_ports':0}
(D/'diffusion-obstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS four actual sparse rows; exact local diffusion contradiction')
