#!/usr/bin/env python3
"""Prepare a complete, advisory Theory439 facet handoff; never install aliases."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3]
B=Path('campaign-code/theory439')
def load(p): return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,d):
 b=(json.dumps(d,indent=2,ensure_ascii=False)+'\n').encode();p=R/p
 if p.exists() and p.read_bytes()!=b: raise ValueError('Choose a new immutable version: '+str(p))
 p.write_bytes(b);return pin(p.relative_to(R))
K='paper-detour-k3-explicit-nikulin-abelian-bridge'
O='paper-detour-octic-orbit-lattice-marking'
M='paper-detour-curved-octic-integral-descent-extension'
old=load('campaign-code/theory438/root/facet-handoff-v2.json')
opening=load(B/'continuity/execution-scope-v1.json')
admission=pin(B/'root/mathematical-adjudication-v1.json')
kproof=pin(B/'root/k3/integral-abelian-identification-v2.md')
kmark=pin(B/'root/k3/old-marking-comparison-v1.md')
facets={K:[],O:[],M:[]}
def add(cid,facet,status,result,residual,next_test,evidence,guard):
 facets[cid].append(dict(facet=facet,status=status,result=result,residual=residual,next_test=next_test,evidence=evidence,guard=guard,substantive_pass=True,parent_closed=False))
add(K,'actual-Nikulin-and-Kummer-equations','proved-scoped',
 'The actual Y_a is Km(A_a) over C for every a distinct from 0,1,-1, with A_a the specified cyclic-three quotient. The inherited actual quotient and Nikulin equations are the target of the new integral correspondence.',
 'An explicit birational coordinate map from the displayed Y to an explicit Kummer model has not been constructed.',
 'Construct a map on function fields from this actual cyclic-three quotient or identify the precise arithmetic twist; use the proved complex identification as input.',[kproof],
 'Complex K3 isomorphism by integral Hodge correspondence and high-Picard Torelli; not an arithmetic coordinate isomorphism.')
add(K,'degree3-elliptic-gluing-and-donor-identification','proved-scoped',
 'Psi=h_*p^* has multiplier6 and index3 generically; monodromy over C(a,k), k^3=a^2-1, selects the P tensor Q line. The actual quotient H1 wedge gives integral Phi=(1/3)h_*p^*q^* of pairing multiplier2.',
 'Coordinate-level realization and arithmetic descent of the Y/Kummer identification remain separate.',
 'Compute the Galois action on the selected cyclic-three subgroup and compare the resulting Kummer descent cocycle with the actual Y equations.',[kproof,pin(B/'review-k3/independent-lattice-output-v1.json')],
 'Determinant agreement alone does not select the gluing; the wrong stable CM line is rejected.')
add(K,'geometric-integral-marking','proved-scoped',
 'The old pointed donor is literally the same elliptic quotient after matching k. On actual transcendental cohomology Psi-adjoint j_*=2 C_*; direct form factors fix the sign and factor2, with matching multiplier48.',
 'Arithmetic marking and an explicit coordinate isomorphism are pending; no equality of Chow correspondences was proved.',
 'Transport the proved geometric integral marking through the arithmetic cocycle or proposed coordinate map and test the factor2 and orientation.',[kmark,pin(B/'review-k3/independent-marking-output-v1.json')],
 'This completes the old geometric H1/cohomological comparison; numerical branch-cut bases were not required or supplied.')
add(K,'field-descent','partial',
 'The twist E0^-: eta^2=1-xi^3 with rational Q^-=(0,1) yields a Q(a)-model of the now identified complex abelian carrier.',
 'No arithmetic Y_a to Km(A_a) isomorphism or equality of its Galois cocycles is established.',
 'Compute the isomorphism torsor or an explicit rational function-field map, retaining the cube root and quadratic twists.',[kproof],
 'A rational model of a complex carrier is weaker than descent of its isomorphism to the actual Y.')
add(K,'nonisogeny-versus-CM-and-rank-jump','partial',
 'The integral correspondence specializes over the smooth family with extra rational (1,1) classes removed. At a=1/3 the actual non-fixed P gives T(A)=A2(3), T(Y)=A2(6), determinant108.',
 'Other marked CM specializations require their own algebraic sublattice and torsion-line computation.',
 'For any further claimed CM point compute the actual graph classes and primitive orthogonal complement; do not extrapolate the generic rank4 Gram.',[kproof,pin(B/'review-k3/independent-lattice-output-v1.json')],
 'The both-fixed torsion-line hostile gives a different determinant and does not represent the actual marked specialization.')
add(K,'object-level-prior-art','partial',
 'The actual cyclic6 quotient is compared with Garbagnati-Penegini; Kummer scaling and high-Picard Torelli are applied only after the selected integral extension. Known product-quotient and Kummer input is distinguished from the exact marked cyclic-three identification.',
 'No exhaustive priority search for this exact abelian model and old-donor identification is claimed.',
 'Compare the explicit A_a, kernel and Y_a with primary degree-three-glued models, including any explicit coordinate maps or arithmetic twists.',[pin(B/'root/k3/source-adapters-v1.json')],
 'An object-family match or known existence theorem is not novelty of the particular integral marking.')
o=load(B/'octic/facet-receipts-v1.json')
for x in o['facets']:
 add(O,x['facet'],'proved-scoped' if x['status']=='proved-scoped-extension-advisory' else 'partial',x['advance'],x['residual'],x['next_producer'],[pin(B/'octic'/q) for q in x['evidence']],x['falsifier'])
m=load(B/'moving/investigation-feedback-v1.json')
nexts={
 'ambient-integral-plane':'Use all eight actual marked translates in the next cycle construction, retaining J^delta, branch sign and the 8Z^4 lattice; pursue global monodromy only with a new actual producer.',
 'realizable-denominator-bound-and-optimality':'Construct an alternative integral family for the complete C1 or C2 class, or compute a higher-order obstruction; also compute marked exceptional contributions of the resolved inverse to test a lower denominator.',
 'field-and-cover-descent-with-sheet-choices':'Compute integral Chow descent for a chosen actual cycle over a retained quadratic field; distinguish a descended orbit sum from a descended individual seed.',
 'other-marked-branches':'Test an actual producer outside the eight coordinate translates before claiming an arbitrary V_k branch; retain the two mirrored base branches and four markings each.',
 'singular-specialization':'Use the order4 smoothing and explicit local normal form to construct a regular or semistable target model, then compute a marked cycle specialization and vanishing-cycle comparison.',
 'distinct-degree64-inverse-exceptional-corrections':'Compute p^* of one marked integral target in the proved three-stage blowup decomposition, identify the actual exceptional divisors and push them forward, retaining the non-Tate surface contributions.'}
for x in m['facets']:
 proof='inverse-resolution-proof-v1.md' if x['facet']=='distinct-degree64-inverse-exceptional-corrections' else 'moving-advances-proof-v1.md'
 add(M,x['facet'],'proved-scoped' if x['facet'] in ('ambient-integral-plane','other-marked-branches') else 'partial',x['pass_result'],x['remaining'],nexts[x['facet']],[pin(B/'moving'/proof),pin(B/'review-moving/manifest-v1.json')],
 'The actual retained equations and original marking are required. Scope is the proved smooth family or expressly specified local boundary; no moving integrality, optimality, full descent or singular specialization follows automatically.')
assert set(facets)==set(old['facets'])==set(opening['active_commitment_ids'])
assert sum(map(len,facets.values()))==19
for cid,rows in facets.items(): assert [x['facet'] for x in rows]==[x['facet'] for x in old['facets'][cid]]
handoff=dict(schema='Theory439FacetHandoff-v1',prepared_by='continuity engineer from frozen root-admitted mathematics',adjudication_owner='root',root_mathematical_admission=admission,inherited_facet_handoff=pin('campaign-code/theory438/root/facet-handoff-v2.json'),facets=facets,facet_count=19,mathematical_active_parents=3,full_parent_closed=False,automatic_promotions=0)
href=write(B/'root/facet-handoff-v1.json',handoff)
latest={
 K:'The specified cyclic-three abelian surface is the actual complex Kummer carrier for all smooth parameters. The old geometric H1 and transcendental correspondence are now compared, and the actual a=1/3 CM lattice and rational carrier model are computed. Arithmetic isomorphism, coordinate map and further priority/CM facets remain pending.',
 O:'Actual128 schemes and all ten arithmetic subgroup images are computed; the integral rational orbit image equals the index256 norm image, and explicit saturated Q-equations give a nonzero cycle. A primitive rank38 sector and16 A1 nodes with refined intersection are established. Full Chow descent, alternate moving support and complementary sectors remain pending.',
 M:'An actual order128 scheme stabilizer yields denominator128 for moving basis cycles and16 for8v; all eight component markings are computed. Individual central supports are first-order obstructed while complete C1/C2 cancel. The distinct degree64 inverse is principalized through64+16+512 centers; marked exceptional coefficients and singular specialization remain pending.'}
priority={
 K:'Determine the arithmetic twist/cocycle or construct an explicit Y-to-Kummer coordinate map using the proved selected integral gluing and old donor marking.',
 O:'Construct an actual smaller-field integral cycle outside the proved restricted norm image, starting from one missing invariant generator or complementary plane translate with explicit arithmetic action.',
 M:'Compute one marked exceptional pullback on the resolved degree64 map, or construct an alternative support for the full C1/C2 class; keep moving denominator optimality and integral descent distinct.'}
plan=load(B/'continuity/closure-plan-template-v1.json')
parents=[]
for cid in [K,O,M]:
 parents.append(dict(commitment_id=cid,status='partial',latest_result=latest[cid],next_action=priority[cid],original_completion_test=plan['attempts'][cid]['original_completion_test_reference'],facets=facets[cid],evidence=[admission,href]))
successor=dict(schema='Theory440RecommendedMathematicalHandoff-v1',status='COMPLETE-HANDOFF-NOT-A-SUCCESSOR-OPENING',active=parents,facet_count=19,deferred_commitment_ids=opening['deferred_commitment_ids'],inherited_deferred_watch_changes=opening['inherited_deferred_watch_changes'],activated_operational_watch=opening['activated_from_deferred_watch_changes'],watch_boundary='Exact inherited6065-event boundary. Theory439 staged successor-execution-scope.json must supply any new watched sequence; do not treat this inherited map as the post-closure map.',complete_opening_scope=pin(B/'continuity/execution-scope-v1.json'),root_admission=admission,facet_handoff=href,inherited_full_return_scope=opening['inherited_complete_scope'],return_condition=opening['return_condition'],paper_acceptance=False,full_frontier_execution_claimed=False,deferred_execution_credit=0,automatic_promotions=0,
 source_execution_requirement='Reserve and execute at least25% substantive effort with pinned mechanisms on actual receiver operands; recompute allocation at the next opening.',
 recommended_cross_facet_tests=[
  'Compare the actual K3 arithmetic cocycle with an explicit degree-three quotient function field; a rational carrier alone cannot answer it.',
  'Use the new scheme-level stabilizer and orbit census to separate geometric redundancy from arithmetic descent; a diagonal stabilizer cannot divide an arithmetic norm.',
  'Use full C1/C2 obstruction cancellation to seek an alternative support rather than repeat the now obstructed componentwise continuation.',
  'Use the resolved degree64 map as an actual pullback/pushforward producer; calculate exceptional marked coefficients before proposing an integral inverse.',
  'Combine the singular residual-surface resolution with the actual order4 ambient smoothing only after a regular or semistable total-space model exists.',
  'Expand the rank38 algebraic sector through actual independent plane translates and arithmetic action, preserving primitive-saturation obligations.',
  'Keep object-level primary-source comparison active for every proposed paper theorem; user acceptance remains the detour exit condition.'])
sref=write(B/'continuity/successor-mathematical-scope-v1.json',successor)
print(json.dumps(dict(status='PREPARED',facet_handoff=href,successor_mathematical_scope=sref,facets=19,active=3,deferred=275),indent=2))
