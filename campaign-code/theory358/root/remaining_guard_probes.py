from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def multiply(a,b):return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)]for i in range(2)]
def add(a,b):return [[a[i][j]+b[i][j] for j in range(2)]for i in range(2)]
I=[[1,0],[0,1]];Z=[[0,0],[0,0]]
projectors=[]
for r in [Q(0),Q(1,3),Q(-7,5)]:
 p=[[1,r],[0,0]];q=[[0,-r],[0,1]]
 assert multiply(p,p)==p and multiply(q,q)==q and multiply(p,q)==Z and multiply(q,p)==Z and add(p,q)==I
 projectors.append(dict(parameter=str(r),image='span(1,0)',kernel='span(-r,1)',idempotent=True,complementary=True))
# Signs are literal oriented exterior words; nonunit2 requires division.
left=[1,2];right=[2,1]
sign=lambda word:(-1)**sum(word[i]>word[j] for i in range(len(word)) for j in range(i+1,len(word)))
assert sign(left)+sign(right)==0 and Q(1,2).denominator!=1
# x^2+y^3 under x->x+1 has new constant and degree1 terms.
pulled={(2,0):1,(1,0):2,(0,0):1,(0,3):1}
assert max(sum(m)for m in pulled)==3 and any(sum(m)<3 for m in pulled)
# Actual char3 polynomials: inseparable and prime-to-p maps.
deriv=lambda coeff,p:[(i*c)%p for i,c in enumerate(coeff)][1:]
assert deriv([0,0,0,1],3)==[0,0,0] and deriv([0,0,1],3)==[0,2]
import sys;sys.path.insert(0,str(R/'apoly'))
import theory358_thorin as thorin
packet=thorin.fixture();c=thorin.receive_packet(packet)['analysis']['result']['construction']
first,last=c['Thorin_atoms'][0],c['Thorin_atoms'][-1]
assert Q(first['mass_interval'][0])>Q(last['mass_interval'][1])
results=dict(schema='Theory358RemainingFacetExactControls-v1',projectors=projectors,
 exterior=dict(ordered_signs=[sign(left),sign(right)],field_lift='1/2',integer_lift=False),
 filtration=dict(pullback_terms=[[list(m),v]for m,v in pulled.items()],filtered_degree=3,homogeneous_cast=False),
 inseparable=dict(characteristic=3,frobenius_degree=3,frobenius_derivative=[0,0,0],prime_to_p_degree=2,prime_to_p_derivative=[0,2],generic_inverse_supplied=False),
 measure=dict(first_cell_mass=first['mass_interval'],last_cell_mass=last['mass_interval'],uniform_cube_mass_cast=False,law_atoms_supplied=False),
 question_pin=dict(path='campaign-code/theory358/root/guard-questions-before-probe.json',sha256=sha256((R/'campaign-code/theory358/root/guard-questions-before-probe.json').read_bytes()).hexdigest()),
 authority='exact local guard controls; complete original adapters remain missing',automatic_promotions=0)
(R/'campaign-code/theory358/root/remaining-guard-probes.json').write_text(json.dumps(results,indent=2,sort_keys=True)+'\n')
print('PASS five new exact guard families')
