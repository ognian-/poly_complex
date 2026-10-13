"""Additive current-receiver precision after independent publication review."""
from pathlib import Path
import json,hashlib,copy
D=Path(__file__).parent;R=D.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,v):
 b=v.encode()if isinstance(v,str)else(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b
 if not p.exists():p.write_bytes(b)
C={
5:'Integral LEFT signed-skew degree-nine coefficient kernel of rank125; the relation lattice has rank160. Its336 multiplied degree-eight relation columns span integrally, with next relation rank176. The degree-at-most-nine ring acts on its220-dimensional integral regular module.',
6:'Original conditional source event and graph labels with the new stopped ternary decoder: the first digit specifies the instruction stopping tag, later finite digit blocks remain conditionally independent, and the diffuse remainder is retained externally. The actual original native instruction table and inverse are used.',
8:'Actual stopped ternary native words, original graph labels, stopping tag tau and the162 checked conditional product cells. Retained external diffuse digits give a separate measurable product-law receiver; instruction time is not a physical clock.',
9:'Original rational angular center and pinching reference, now with spatial corrections epsilon*g and epsilon*eta held real while constant entries are phased. Its negative leading curvature is separate from the earlier simultaneous full-entry phase family. The nonconstant spatial-phase cost is a third explicitly separate variation.',
11:'Original lower-anchor event with retained external diffuse residual, new actual stopped ternary blocks, and the separate explicit same-force polynomial shear. Initialization, boundary data and original physical observation are not identified.',
13:'Literal time-five Thorin law compared to five positive BetaPrime(5/2,1/2) scales, fixed fifth inverse scale25, six right Mellin residues and requested rational p1,p2 in the corrected original-value rectangle. The64-cell certified family contains an original-value fibre without identifying an arbitrary rational request with it.',
25:'Expanded actual Q2 lattice star carrier with67 vertices,187 edges and121 chambers and recomputed coefficient boundaries. Separately, the three-chart complex P2 bundle O(1) plus O(-1) plus O has a retained gauge yielding noncommuting transitions; a common cocharacter is not a base-field identification.',
26:'The actual common-denominator Ainf product E with delta=1-S and two-term cone E plus c0_I(E) to c0_I(E), differential delta at the first coordinate plus1-R. Uniform-in-tail product-I-adic seminorms and common-denominator localization are part of this receiver; both ker(delta) and coker(delta) are retained.',
27:'The same common-denominator uniform-tail cone for the actual T_h matrices, with same-row xi-to-xi-cubed Frobenius and its nonzero transition commutator. Exact W3(F4[e]/e10) coordinate operators are separate available operands for an h-changing or derived F/V/R square.',
30:'Original open-strip shear with rho=viscosity=1+x and prescribed force(0,x), now an explicit polynomial time-dependent velocity satisfying rho*W_t-(rho*W_x)_x=x. Initial velocity and boundary traction change; the former failed compact kick remains historical.',
35:'Original scalar critical-log cusp with the specified nonfilling M9 pinching trajectory, rank-six support retained in a fixed reducing M6 corner. The normalized corner profile has a positive floor at positive time, while the global M9 floor is zero.',
36:'Changed periodic two-torus with rho=2+cos(2*pi*x) and force(0,sin(2*pi*x)*cos(t)) prescribed before solving. The periodic resolvent shear uses (A+i)^-1 and has identity full-period Poincare map. The original rho=1+x force(0,x) initialization remains a distinct target.',
40:'Actual stopped finite ternary input with retained native word, graph and stopping labels, exact inverse and external diffuse remainder. Separately, four unchanged-table words retain rational input/precision for the real interval observer; no native exp/Log primitive is added.',
41:'Changed positive-mixture observer problem with normalization, six right Mellin residues, both requested regular values p1,p2 and five positive scales with fifth inverse25. The earlier fixed four-observer boundary optimum is a separate historical receiver.',
44:'Four actual unchanged-table native words retain rational input and precision for the separately interpreted x+x^x real-output observer on[1,2]. The output semantics use certified interval series and derivative-bracket inverse, not a new unchanged-language exp/Log instruction.',
49:'Actual growing stopped ternary native storage, independent later integer blocks and a dependent shared-numerator pair. Retained external diffuse streams provide separate independent-law legs; full diffuse Gamma execution and physical observation remain targets.',
52:'Actual inverse-Jacobian metric/density and third-jet chart, original Work2 ordered324-cell metric on punctured E_i squared, and the integral259-top-coordinate linking retract. The literal K3 cover supplies a separate oriented Gamma/Beta branch period; no original marked Hodge or physical identification joins these receivers yet.',
53:'The35 literal histories with1225 explicit action-groupoid arrows and42875 composition checks, multiplied by the actual arithmetic group N with22 generators and31 relations. Retained N isotropy preserves cup/Bockstein and nine free H2 directions; the original recorder attachment and clock remain separate.',
54:'The full original61-variable central fibre from the486-coordinate324-equation radius-one-half problem, now exhaustively counted as120497512448 with13422918400 orbits and exact stabilizer strata. The separator and reverse-order half-count are computational inputs; the broader phase fan remains open.',
55:'Original Work2 metric and all85 periods on the branch releasing active coordinate162 at t=1680 and extending through the certified dual wall1783.3143519350467, plus an independently changed84-parameter point. Symmetric Green residue forms on punctured U give a separate mass/domain receiver with rank71 covariance defect.',
62:'Actual nontracial path-labelled PF AF tower with off-diagonal adapted martingale matrix noise, retained row/column covariance and modular bands. The geometric scalar inclusion uses conjugated Phi_W and transported domain; the new block-end filtration is a changed generator.',
65:'Actual stopped ternary native integer blocks and retained source carry, with original graph/stopping labels. Off-diagonal PF operator noise has a separately labelled state; external diffuse law, infinite native history and physical clock are not identified.',
72:'The literal324 oriented-cell basis,81 boundary-mark columns and original weighted metric R. Nonnegative unital all-mark matrices, integral R-self-adjoint projections and changed two-cell conditional averages are distinct from the previously rejected prescribed DPP kernels.'}
old=json.loads((D/'selected-records-input-v1.json').read_text());new=copy.deepcopy(old);changes=[]
for r in new['records']:
 n=r['ordinal']
 if n in C:changes.append(dict(ordinal=n,field='actual_receiver',previous=r['actual_receiver'],current=C[n]));r['actual_receiver']=C[n]
 if n==4:r['statement']=r['statement'].replace('ontoZ5,','onto Z/5Z,')
text=(D/'mathematical-adjudication-v1.md').read_text();text='\n'.join(x.rstrip()for x in text.splitlines())+'\n';text=text.replace('ontoZ5,','onto Z/5Z,')
text+='\nIndependent publication review identified inherited receiver labels that no longer described the current constructions. This additive revision retains the frozen v1 selection and fixes current receiver dimensions, degree, phase family, force, stopped inputs, topology, scale count and completed central count. It does not alter the proofs or promote their authority. In particular, the arithmetic Chow image is the finite group Z/5Z, while Z_5 elsewhere denotes the coefficient ring.\n'
freeze(D/'mathematical-adjudication-v2.md',text);math=pin(D/'mathematical-adjudication-v2.md')
for r in new['records']:r['current_guard_adjudication']=math;r['evidence'].append(math)
freeze(D/'receiver-precision-adjudication-v1.json',dict(schema='Theory398ReceiverPrecisionAdjudication-v1',root_adjudicated=True,automatic_promotions=0,previous_selection=pin(D/'selected-records-input-v1.json'),changes=changes,mathematical_adjudication=math,arithmetic_and_authority_unchanged=True,primary_evidence_unchanged=True))
new.update(previous_selection=pin(D/'selected-records-input-v1.json'),additive_root_adjudication=pin(D/'receiver-precision-adjudication-v1.json'))
freeze(D/'selected-records-input-v2.json',new)
print('PASS additive precision for',len(changes),'current receivers;75 records retained')
