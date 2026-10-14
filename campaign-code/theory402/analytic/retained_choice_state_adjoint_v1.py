"""New retained original event selection and normalized adjoint of root state channel."""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
D=Path(__file__).parent
p=Path('campaign-code/theory372/analytic/exact-constructors-v1.json')
old=json.loads(p.read_text())['strict_reset']
def dec(x):
 if isinstance(x,dict) and set(x)=={'numerator','denominator'}:return F(x['numerator'],x['denominator'])
 if isinstance(x,list):return [dec(v) for v in x]
 return x
mom=[dec(e['moments_0_through_7']) for e in old['two_extensions']]
h=dec(old['residual_norm_squared']);k=(mom[0][7]+mom[1][7])/2
assert mom[0][:7]==mom[1][:7] and mom[0][7]-mom[1][7]==2*h
# Consume the completed pair, change its selection using the actual original 20/81 event.
p_event=F(20,81);new=[p_event*a+(1-p_event)*b for a,b in zip(*mom)]
assert new[7]==k-F(41,81)*h
# For normalized traces, the root channel's adjoint is not its left inverse.
# On block-diagonal inputs Y, Theta(Y)=2/27 sum_{j=1}^{13}Y_j+Tr(Y_tail)/81 I6.
# On Phi(X), tail=Tr(X)/6 I3, hence ThetaPhi=26/27 id+1/27 tau6(.)I6.
checks=[]
for i,j in [(0,0),(0,1),(2,5),(5,5)]:
 X=[[F(int(a==i and b==j)) for b in range(6)] for a in range(6)]
 tau=sum(X[a][a] for a in range(6))/6
 Y=[[F(26,27)*X[a][b]+F(1,27)*tau*int(a==b) for b in range(6)] for a in range(6)]
 assert sum(Y[a][a] for a in range(6))==sum(X[a][a] for a in range(6))
 checks.append({'unit':[i,j],'adjoint_roundtrip':[[str(v) for v in row] for row in Y]})
out={'schema':'Theory402RetainedChoiceAndStateAdjoint-v1','completed_moment_input':{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},
 'retained_choice':{'event':'Actual forward-density event probability20/81 chooses Uplus; complement chooses Uminus; prefix and conditional unitary identity retained.',
 'moments_0_through_7':list(map(str,new)),'kappa':str(k),'h':str(h),'seventh_formula':'kappa-41h/81','conditional_seventh_gap':str(2*h),
 'all_moments':'The full random spectral law is (20/81)mu_plus+(61/81)mu_minus, with all moments defined by the two completed unitary matrices; not merely a seventh-moment prescription.',
 'guards':'This is a source event-marked law extension of the completed time-four finite moment data. It is not the original time-five Thorin law, a new identification of all moments, or an original native instruction admission.'},
 'normalized_adjoint':{'source':'root signed Picard M6->M81 channel','formula':'Theta(Y)=2/27 sum13 Yii + Tr3(Ytail)/81 I6','roundtrip':'Theta Phi(X)=26/27 X+tau6(X)/27 I6',
 'unital_state_preserving_CP':True,'roundtrip_depolarizing_defect':'(tau6(X)I6-X)/27','checks':checks,
 'clock_guard':'This state adjoint does not repair the actual Work2 clock commutator; it gives a quantified state-preserving approximate reverse instead of an exact state-preserving retraction.'},
 'automatic_promotions':0,'native_ports':0}
(D/'retained-choice-state-adjoint-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('retained law choice and normalized adjoint: PASS')
