"""Root-selected mathematical records; no alias installation or promotion."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
H=R/'campaign-code/theory439/root'
def read(p): return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(n,v):
 p=H/n;b=(json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode()
 if p.exists() and p.read_bytes()!=b: raise ValueError('Version changed input: '+n)
 p.write_bytes(b);return pin(str(p.relative_to(R)))
K='paper-detour-k3-explicit-nikulin-abelian-bridge'
O='paper-detour-octic-orbit-lattice-marking'
M='paper-detour-curved-octic-integral-descent-extension'
kp='campaign-code/theory439/root/k3/integral-abelian-identification-v2.md'
km='campaign-code/theory439/root/k3/old-marking-comparison-v1.md'
op='campaign-code/theory439/octic/arithmetic-and-geometry-proof-v1.md'
mp='campaign-code/theory439/moving/moving-advances-proof-v1.md'
mi='campaign-code/theory439/moving/inverse-resolution-proof-v1.md'
reviews=[pin('campaign-code/theory439/review-'+x+'/manifest-v1.json') for x in ('k3','octic','moving')]
rows=[]
def add(id,parents,statement,receiver,guard,remaining,next_test,evidence,service=None):
 rows.append(dict(id=id,parents=parents,statement=statement,actual_receiver=receiver,
  authority_class='proved-scoped-written-with-independent-reconstruction',record_kind='scoped-result',
  guards=guard,remaining_operand=remaining,next_exact_test=next_test,
  canonical_family='Theory435/'+('actual-k3-donor' if parents==[K] else 'actual-octic-residual' if parents==[O] else 'marked-moving-octic'),
  evidence=[pin(p) for p in evidence],callable_services=[service] if service else [],
  root_adjudicated=True,full_parent_closed=False,semantic_executable=False,native_ports=0,automatic_promotions=0))
ks='t439-k3-integral-gluing-checked-v1';os='t439-octic-orbit-descent-checked-v1';ms='t439-moving-compressed-cycle-checked-v1'
add('t439-k3-actual-cyclic-three-abelian-carrier',[K],
 'For every complex a≠0,±1, the actual Y_a:y²=x³−(u²−4a²)³(u−1−a²)² is Km(A_a), where A_a=(Eplus_a×E0)/⟨(P,Q)⟩, Eplus:v²=s³+9s²−24s/(a²−1)+16/(a²−1)², P=(0,4/(a²−1)), E0:η²=ξ³−1, Q=(0,i). The actual degree6 cover selects the cyclic-three integral gluing by monodromy; Φ=(1/3)h_*p* q* is integral and multiplies the transcendental pairing by2.',
 'Actual smooth K3 quotient Y_a and specified degree3 quotient of pointed elliptic curves',
 ['Over C; a≠0,±1; generic rank4 computation extended by the actual flat tensor correspondence, with extra algebraic classes removed at CM','High-Picard Torelli and Kummer theorems are source-dependent written steps; finite checker does not prove them'],
 'An explicit birational coordinate map and arithmetic Y/Kummer twist comparison are absent.',
 'Compute the actual Kummer function field of the specified quotient and compare its descent cocycle with Y over Q(a).',[kp],ks)
add('t439-k3-original-donor-marking-comparison',[K],
 'The original Theory435 pointed donor is literally the elliptic quotient Eplus after retaining k³=a²−1. For the actual degree8 j:S→Y, Ψ†j_*=2 C_* on transcendental cohomology. Direct form factors j*ωY=−4ωS, j_*ωS=−2ωY and Ψ†ωY=3ωB/k fix the factor2 and recover the old correspondence multiplier12.',
 'Original S_a, reduced correspondence C and retained cube-root donor marking',
 ['Actual geometric H1 donor and correspondence equality on transcendental cohomology','No numerical branch-cut symplectic basis or arithmetic isomorphism is asserted'],
 'Explicit coordinate-level Kummer identification and arithmetic marking remain pending.',
 'Use the established correspondence comparison in the actual equation/descent calculation instead of re-solving donor existence.',[kp,km])
add('t439-k3-marked-cm-and-rational-carrier-model',[K],
 'At a=1/3, the actual P is not fixed by the order3 automorphism of Eplus; adjoining its specified diagonal torsion gives T(A)=A2(3) and T(Y)=A2(6), determinant108. Replacing E0 by η²=1−ξ³ and Q by(0,1) gives a Q(a)-model of the complex abelian carrier.',
 'Specified diagonal torsion quotient, including the marked CM specialization a=1/3',
 ['The generic rank4 Gram is not used at the CM point','A rational model of A does not prove a rational Kummer isomorphism with actual Y','Wrong both-fixed torsion line gives a different lattice and is rejected'],
 'Arithmetic twist/cocycle of Y and further marked CM cases remain open.',
 'Compute Galois action on the actual Y/Km(A) Hodge isometry and an additional CM specialization.',[kp],ks)
add('t439-octic-actual-orbit-cycle-descent',[O],
 'The 32768 diagonal phase tuples yield128 distinct reduced schemes, each with diagonal stabilizer256 but trivial arithmetic stabilizer in Gal(Q(ζ8,c)/Q), c⁴=−2. Their integral Q-orbit cycle image equals the computed norm image of index256 in the rank6 fixed lattice. An explicit saturated Q-ideal gives a nonzero orbit cycle of degree128 and original fixed coordinates(2,0,0,0,−5,0). All10 subgroup images and minimal target multiples are computable.',
 '128 actual residual schemes on the signed smooth Fermat octic and their arithmetic orbit cycles',
 ['Only this explicit scheme-family descent image; not the full integral Chow image','Diagonal256 stabilizer is not an arithmetic denominator','Saturation of the three displayed Q-equations is essential'],
 'Integral smaller-field cycle representatives outside this norm image and Chow equivalences remain unknown.',
 'Construct a different geometric family representing a fixed generator outside the norm image and compare its full marked class.',[op],os)
add('t439-octic-primitive-rank38-sector',[O],
 'A complementary plane Π extends Zh²+L_A to a primitive rank38 integral algebraic sector. Two actual witness planes pair with Π as0 and1 and have degree1; disjoint character support makes L_A orthogonal to them. This forces the h² and Π coefficients of every integral vector in the span to be integers. The added Gram block is [[8,1],[1,43]], determinant343, so the full determinant is343·2^276.',
 'Full rank36 residual lattice plus h² and one explicit plane in the signed smooth Fermat octic',
 ['All integral classes in this specified rank38 rational span are algebraic','Not all343 plane-character directions or the full Hodge space','Arithmetic closure of the enlarged sector not calculated'],
 'Additional complementary planes, full arithmetic action and integral saturation of their union remain pending.',
 'Grow a nondegenerate complementary plane sector with integral dual witnesses, then compute its arithmetic orbit and overlap.',[op])
add('t439-octic-nodes-and-refined-self-intersection',[O],
 'Each seed residual surface has exactly16 A1 nodes, locally z²−cuv=0. Its blowup has smooth charts and exceptional(−2) conics. Despite its singularities the embedding into the smooth octic is regular of codimension2: the explicit normal sequence has c1=0 and c2=20h², yielding self-intersection320 and primitive square288.',
 'Actual singular residual complete-intersection surface in the smooth octic fourfold',
 ['Surface singularities are not singular ambient fibres','Regular immersion and refined intersection are checked on the actual equations','No semistable ambient family or singular specialization theorem supplied'],
 'Semistable ambient degeneration and specialization of marked cycles remain unresolved.',
 'Compare these local node resolutions with the independently identified moving ambient singular boundary.',[op])
add('t439-moving-geometric-stabilizer-denominator128',[M],
 'An actual order128 subgroup fixes the saturated ruled-surface ideal. Collecting the2048-term marked recipe into16 cosets reduces its common coefficient denominator to lcm(den((q−p)/128),den((q+p)/128)); for the integral generators8v1,8v2 the bound is16. This is a constructive moving bound, while central integrality remains supplied by C1,C2.',
 'Actual retained smooth moving cover and saturated ruled-surface cycle, in original v1,v2 marking',
 ['Scheme stabilizer proved by native graph and saturation identities, not only cohomology','No optimality or moving integral8v realization','Supplied checker decides integrality of this displayed recipe only'],
 'Moving optimal denominator and an integral representative of8v1 or8v2 remain unknown.',
 'Use the reduced recipe and component obstruction to seek alternative integral geometric representatives.',[mp],ms)
add('t439-moving-eight-sheets-original-marking',[M],
 'All eight coordinate translates of the retained component have explicit original marking J^δ, J(A,B,C,D)=(−D,C,−A,−B), J⁴=−I and J⁸=I. They give four marked sheets over each of two base branches t(s),−t(s), transporting8Z^4 and the corresponding integral Hodge plane without erasing sheet choices.',
 'Actual coordinate transformation y↦ζ8^δ y on the retained smooth cover',
 ['All eight retained coordinate translates, not arbitrary Hodge branches','Residue volume and original ABCD coordinates retained','Field-of-definition statements retain the chosen cover'],
 'Other marked branches and integral field descent remain open.',
 'Apply the same original-residue comparison to a genuinely new Hodge branch or changed arithmetic cover.',[mp],ms)
add('t439-moving-component-obstruction-and-integral-cancellation',[M,O],
 'For the actual Hodge tangent, all128 individual full residual classes have nonzero Jacobian-ring obstruction:64 permit only slope+1 and64 only slope−1. Every component in the26-term C1 and28-term C2 is individually obstructed, while each complete signed integral combination cancels. A changed slope2 fails. Thus componentwise transport of these particular representatives is obstructed.',
 'Central C1,C2 residual representatives and the actual curved-octic tangent in the geometric Jacobian ring',
 ['First-order cohomological obstruction blocks these components, not every representative of their total class','Cancellation does not prove a flat integral cycle family','Tangent membership alone does not determine the original marking'],
 'An alternative integral cycle representative or higher-order integral cycle deformation remains missing.',
 'Search for a noncomponentwise geometric representative with the same full marked class, or compute a higher obstruction on a candidate.',[mp,op])
add('t439-moving-explicit-degree64-inverse-resolution',[M],
 'The actual degree64 inverse rational map is principalized by blowing up64 disjoint surfaces, then16 disjoint surfaces, then512 disjoint P1 curves. Exact local ideals and all charts prove smooth centers and a proper generically finite map p with p_*p*=64. The final stage contributes1024 Tate H4 classes; the earlier surface-center contributions include non-Tate pieces.',
 'Theory295 actual C_s×C_t×Fermat-surface map on smooth curve parameters',
 ['This is the distinct inverse map, not the degree6 K3 or cylinder correspondence','Exceptional decomposition follows the proved smooth blowup sequence','No marked pullback coefficients or integral inverse for8v supplied'],
 'Actual marked exceptional coefficients and saturation of the integral image remain uncomputed.',
 'Pull one specified marked8v class through the explicit three-stage resolution, including every exceptional summand.',[mi])
add('t439-moving-singular-boundary-local-receiver',[M,O],
 'At s=±2 and t²≠4 the actual octic has four isolated singularities of local form u²−a⁸+b⁸+c⁸+t b⁴c⁴−d⁸, each with Milnor number2401. The retained branch has order4 smoothing at ell²=3. At t=±2 the Jacobian becomes positive-dimensional, giving an exact hostile boundary.',
 'Actual boundary of the retained curved-octic family',
 ['Local singularity calculation only; excludes t²=4','Order4 base contact does not by itself construct a semistable model','No marked-cycle specialization or integral transport asserted'],
 'A semistable model, vanishing-cycle marking and cycle specialization remain pending.',
 'Construct a controlled local base change/resolution and trace one retained marked cycle through it.',[mp])
put('selected-records-v1.json',dict(schema='Theory439SelectedRecords-v1',records=rows,root_adjudicated=True,automatic_promotions=0))
put('mathematical-adjudication-v1.json',dict(schema='Theory439MathematicalRootAdmission-v1',adjudicated_by='root',root_adjudicated=True,status='ADMITTED-SCOPED-WITH-GUARDS',independent_reviews=reviews,proofs=[pin(x)for x in(kp,km,op,mp,mi)],decisions=[dict(id=r['id'],statement=r['statement'],guards=r['guards'],remaining=r['remaining_operand'])for r in rows],full_parent_closures=0,native_additions=0,formal_kernel_claims=0,automatic_promotions=0))
b=read('theory438-search-current-v2.json');lib=read(b['reviewed_frontier']['manifest']['path'])
old={r['id']:r for l in lib['libraries']for r in read(l['records']['path'])['records']}
oldq=read(b['reviewed_frontier']['current_receiver_qualifications']['path'])['qualifications']
qids={r['record_id']for r in oldq}
for ref in b['reviewed_frontier'].get('qualification_overlays',[]):qids.update(r['record_id']for r in read(ref['path'])['qualifications'])
mapping={
 't438-k3-actual-Kummer-quotient':0,'t438-k3-explicit-donor-three-isogeny':1,
 't437-k3-quotient-side-Kummer-existence':0,'t435-k3-picard-jumps-and-explicit-cm-correction':2,
 't438-octic-full36-ambient-integral-sector':4,'t438-octic-full-arithmetic-transfer':3,
 't438-octic-full-original-marking':8,'t438-moving-full-plane-integral-lattice':6,
 't438-moving-actual-cover-rational-descent':7,'t438-moving-central-integral-cycle-witnesses':8,
 't437-curved-marked-plane-equation-inverse':6}
qual=[]
for id,i in mapping.items():
 r=rows[i]
 h=sha256(json.dumps(old[id],sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).hexdigest()
 qual.append(dict(record_id=id,historical_record_sha256=h,current_statement='Inherited scoped result retained. Theory439 advances the receiver: '+r['statement'],current_guards=r['guards']+['The historical record is preserved; this qualification does not enlarge its original proof.'],evidence=r['evidence'],native_execution=False,automatic_promotions=0))
put('receiver-qualifications-v1.json',dict(schema='ReviewedRecordQualificationOverlay-v1',adjudicated_by='root',root_adjudicated=True,qualifications=qual,replaces_record_ids=sorted(set(mapping)&qids),automatic_promotions=0))
put('coordinate-selection-v1.json',dict(coordinates=[
 ['k3-gluing',rows[0]['id'],dict(cover_degree=6,integral_index=3,pairing_multiplier=2)],
 ['k3-marked-CM',rows[2]['id'],dict(parameter='1/3',T_A='A2(3)',T_Y='A2(6)',det_T_Y=108)],
 ['octic-arithmetic',rows[3]['id'],dict(schemes=128,arithmetic_stabilizer=1,fixed_rank=6,norm_index=256,rational_cycle_degree=128)],
 ['octic-rank38',rows[4]['id'],dict(rank=38,determinant='343*2^276',primitive=True)],
 ['octic-refined',rows[5]['id'],dict(nodes=16,self_intersection=320,primitive_square=288)],
 ['moving-recipe',rows[6]['id'],dict(stabilizer_order=128,cosets=16,basis_denominator_bound=128,integral_generator_bound=16)],
 ['inverse-resolution',rows[9]['id'],dict(degree=64,first_surfaces=64,second_surfaces=16,final_curves=512,final_Tate_rank=1024)],
 ['singular-boundary',rows[10]['id'],dict(points=4,Milnor_number=2401,branch_contact=4)] ]))
print(json.dumps(dict(records=len(rows),qualifications=len(qual),automatic_promotions=0)))
