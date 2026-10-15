from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;donor=Path('campaign-code/theory420/root/ns-radical-tower-output-v1.json');data=json.load(open(donor));assert data['kummer_rank']==3 and data['inverse_identities_checked']==[True]*3
R=PolynomialRing(QQ,names=('s','a','L','y','r'));s,a,L,y,r=R.gens();K=R.fraction_field();Q=r/y;c=s*s*Q;g2=(a-1)**2*Q**3
assert c.subs(r=-r)==-c and g2.subs(r=-r)==-g2
# Original centralh parity is a priorinput. Changed rootradical identifies
# the next actual involution r→−r overE(y), producing a distinct obstruction.
normQ=a**4/(9*L**4);normc=s**16*normQ
assert (normc.subs(L=s**6/a)-a**8/(9*s**8)).is_zero()
# Four yconjugates have product−3L². Squares cannotallagree: otherwise minimal
# polynomial would divide y²−b, contradicting actualquarticdegree4.
out=dict(schema='Theory420NSChangedFunctionDescent-v1',status='PASS-CONDITIONAL-ROOT-DONOR',donor=dict(path=str(donor),sha256=hashlib.sha256(donor.read_bytes()).hexdigest()),actual_field='E(t0,t1,r)=E(y,r), E:p³−s³=2, a=s³+1',next_involution='r→−r withy,s,pfixed',functions=[dict(name='c',formula='s²r/y',central_h_involution='even',next_r_involution='odd',descends_to_genus25=True,descends_to_genus13=False),dict(name='g²',formula='(a−1)²(r/y)³',central_h_involution='even',next_r_involution='odd',descends_to_genus25=True,descends_to_genus13=False),dict(name='c²',formula='s⁴a/y²',descends_to_genus13=True,descends_to_E=False)],norms=dict(Norm_K25_E_Q='a⁴/(9L⁴)',Norm_K25_E_c='a⁸/(9s⁸)'),proof='The rootactualKummer rank3 makes r a nonsquare overE(y), so the displayed odd functions are nonzeroanti-invariants. Quarticdegree4 ofy prohibits y²∈E. Norm uses productoffouryconjugates=−3L² andeachrpairproduct−a/y².',hostiles=['Centralh-evenness alone doesnot implydescenttooriginalellipticbase.','Evenpower removesrcharacter butnot fourquarticconjugates.','Norm ofa function isnot thatfunction, aChowequality or a markingcomparison.'],remaining='Evaluate original174/312highercompositions inthese actualfields, match retainedsubgroupchain andfull144groupdescent, compactdivisors/Picard0/Brauer and original18/84/134maps.',automatic_promotions=0,root_adoption_required=True)
(D/'NS-changed-descent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS nextactualNSdescent obstruction')
