from pathlib import Path
from hashlib import sha256
import json
D=Path('campaign-code/theory421');H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n;assert not p.exists();p.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
base=pin(H/'proposed-records-v2.json');rows=[]
def add(id,cs,question,done,completion,guards,evidence):
 rows.append(dict(id=id,consumer_test_ordinals=cs,question=question,next_exact_test=question,completed_scoped_input=done,completion_test=completion,guards=guards,evidence=list(map(pin,evidence)),question_status='pending',reopening_conditions=['A changed exact source, period, integral, geometric, branch or coefficient producer supplies the named missing input.'],automatic_promotions=0,full_parent_closed=False))
add('t421-root-marked-octic-recipe-family-integral-transfer',[77,79,19,23,24,29,52,76,78,82,84,85,88,89],
 'Transport the now marked rational V1 equation recipe along the actual smooth curved-octic family using the original algebraic graph family and flat marking, then construct the original24 integral/Pham comparison and examine the first boundary specialization.',
 'Both original intersection signs are computed. The four branch matrices and self-contained saturated-ideal recipe are admitted on the Fermat receiver.',
 'Provide an actual family of equation cycles, its flat marked class and specialization/branch comparison on a declared domain; independently check the integral comparison or retain its explicit residual.',
 ['Relative existence from Theory296 is an input, not a new open existence question.','The1/16 inverse is relative to rational signed cycles, not an integral saturation bound.','No Chow equality or arbitrary Hodge-class inverse follows.'],[H/'octic_marked_recipe_v2.py',H/'mathematical-review-admission-v1.json'])
add('t421-root-ns25-to-top24-period-comparison',[83,88,89,10,17,18,23,24,29,35,43,62,68,70,76,78,80,82,84,85],
 'Construct the24 h-odd holomorphic differentials of the actual C49 top cover, then integrate the full49 basis on the actual98 geometric cycles with original branches and cup/Prym gluing.',
 'The actual C25 basis has25 explicit compact-regular forms, and integral has a retained symplectic basis and49 source braid-relation disks.',
 'Verify compact regularity, independent character ranks and completeness of the24 added forms; construct actual marked periods and compare to the geometric cycle model before identifying Hodge-star or original K3/Work2 maps.',
 ['CurveH1, K3H2 and octicH4 are different receivers.','A source braid presentation needs actual geometric tethers.','Character projector denominators do not remove integral gluing.'],[H/'ns-holomorphic-basis-output-v1.json',D/'review-root-math/advisory-v1.json'])
add('t421-root-retained-degree96-conic-producer',[88,23,24,29,76,78,80,82],
 'Use the actual degree96 retained coefficient field to adjoin marked principal cube roots and cyclotomic constants, select root2, and compute the original three conic subresultants and intersection points.',
 'The rank-six quotient over Q(g0) and the retained root1 embedding are checked. Root2 is not any i^k times root1.',
 'Compute and certify the actual conic differences/intersections with retained embeddings and recover their pencil parameters before claiming new I2 fibers or Jacobian/torsor equations.',
 ['Excluding four simple expressions does not prove root2 is outside the degree96 field.','Field construction alone is not a geometric intersection.'],[H/'pencil-relative-extension-output-v3.json',D/'review-root-math/pencil-companion-check-v1.json'] if(D/'review-root-math/pencil-companion-check-v1.json').exists()else[H/'pencil-relative-extension-output-v3.json',D/'review-root-math/advisory-v1.json'])
add('t421-q8-order-eight-orientation-beyond-C4-restrictions',[4,16,73,83],
 'Construct the oriented higher attaching comparison from the original272 arithmetic relation disks to the actual S3/Q8 or normalized-bar generator; detect the order8 choice beyond all C4 restrictions.',
 'There is now an oriented S3/Q8 bar3cycle of exact order8, while the original arithmetic comparison still stops in degree2.',
 'Supply the original higher cellular/bar chain map, orientation and cup/mark comparison identifying the order8 generator, not merely its three order4 restrictions.',
 ['The oriented target donor does not close the original source comparison.','Full120 coefficients and the original rank8 summand retain separate guards.'],[H/'blind-lead-routing-v1.json',D/'review-integral-analytic/advisory-v1.json'])
add('t421-AS3-A5-complete-Frobenius-extension-congruence',[15,22,31,43,51],
 'At the earliest permitted residue extension n=8, construct or reject an actual integral O-equivariant source-to-A5 map with the original quotient marking; inspect the full n=24 possibility if the retained invariants justify it.',
 'For every n, common Frobenius-power degree is4 if24 divides n,2 if8 divides n but24 does not, otherwise0. A5 has an integral nonpolarized O action with k^2=-2.',
 'Verify an explicit map on the retained integral lattices, F^n/V structure and O action, together with requested marking/polarization/filtered guards; common eigenvalues alone do not suffice.',
 ['This criterion reopens a qualified extension receiver without changing the original F3 obstruction.','No algebraic endomorphism, polarized lift, physical95 or solid comparison is supplied.'],[D/'review-geometry/extension-discovery-advisory-v1.json',D/'review-geometry/advisory-v1.json'])
save('new-discovery-questions-v1.json',dict(schema='Theory421RootNewDiscoveries-v1',automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',questions=rows,original_broad_predicates_unchanged=True))
sid='openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026'
source=dict(id=sid,source_id=sid,source_aliases=['openai-Gale-curves','openai-Gale-faithful-cyclic-character-rank'],source_provenance=pin(Path('/home/ogi-agent/github/openai/math/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026/build/paper.tex')),consumer_test_ordinals=[83,88,89,23,24,29,35,70,76,82,84,85],producer_implementation_ordinals=[83,88,89],source_mechanism='Faithful cyclic character H1 rank2g+r-2 and Hodge-preserving idempotents, lines660–719, adapted to actual quadratic NS character covers.',completed_scoped_input='Explicit25-form C25 basis with compact valuations, independent ranks and actual pullbacks.',next_source_application='Construct the24 top-cover h-odd forms and actual marked periods, retaining ramification, integral gluing and original receiver comparisons.',guards=['No global CM-supply or general Hodge theorem imported.','Current propagated consumer joins are one implementation family with zero extra research credit.'],exact_source_read=pin(H/'source-read-v1.json'),actual_execution=[pin(H/'ns-holomorphic-basis-output-v1.json'),pin(H/'ns-holomorphic-basis-derivation-v1.md')],automatic_promotions=0,source_first_appearance_credit=0,canonical_identity_note='Already in the corpus; this is a newly active followup identity. Literal source41 concerns a different paper and is unchanged.')
save('new-source-followups-v1.json',dict(schema='Theory421RootSourceFollowups-v1',automatic_promotions=0,questions=[source],additional_source_followups=[source],root_adjudicated=True,adjudicated_by='root'))
