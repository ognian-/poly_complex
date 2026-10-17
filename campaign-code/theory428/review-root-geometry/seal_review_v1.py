"""Seal advisory evidence; this script never changes atlas or author artifacts."""
from pathlib import Path
from hashlib import sha256
import json
from datetime import datetime,timezone

D=Path(__file__).resolve().parent;R=D.parents[2]
def pin(path):
    p=Path(path);p=p if p.is_absolute()else R/p
    b=p.read_bytes()
    return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((R/path).read_bytes())
input_paths=[
 'AGENTS.md',
 'campaign-code/theory428/root/mathematics-review-input-v1.json',
 'campaign-code/theory428/root/proposed-records-v1.json',
 'campaign-code/theory428/root/proposed-records-v2.json',
 'campaign-code/theory428/root/source-execution-v1.json',
 'campaign-code/theory428/root/c49-polarization-derivation-v1.md',
 'campaign-code/theory428/root/c49-quotient-curves-derivation-v1.md',
 'campaign-code/theory428/root/octic-integral-cover-derivation-v1.md',
 'campaign-code/theory428/root/c49_projector_envelope_v1.py',
 'campaign-code/theory428/root/c49_elliptic_transfer_v1.py',
 'campaign-code/theory428/root/c49_quotient_curves_v1.py',
 'campaign-code/theory428/root/cyclic_dual_norm_v1.py',
 'campaign-code/theory428/root/c49-quotient-curves-output-v1.json',
 'campaign-code/theory428/root/cyclic-dual-norm-output-v1.json',
 'campaign-code/theory428/root/candidate-contracts-v1.json',
 'campaign-code/theory428/geometry/octic-constant-algebraicity-derivation-v1.md',
 'campaign-code/theory428/geometry/probe_octic_higher_jets_v1.py',
 'campaign-code/theory428/geometry/probe_octic_constant_geometry_v1.py',
 'campaign-code/theory428/geometry/source-execution-manifest-v1.json',
 'campaign-code/theory428/root/geometry-review/constant_character_reconstruction_v1.py',
 'campaign-code/theory428/root/geometry-review/constant-character-reconstruction-output-v1.json',
 'campaign-code/theory427/root/octic_projected_ideals_v1.py',
 'theory294-hodge.md','theory295-correspondence.md','theory296-review-relative.md',
 'campaign-code/theory385/root/prismatic/sources/milne-JVs-2021-extracted.txt',
 'campaign-code/theory427/root/sources/milne-cft-v403.txt',
 'campaign-code/theory428/geometry/sources/Movasati-periods.pdf',
 '/tmp/theory428-milnor-morse.pdf']
reconstruction=json.loads((D/'reconstruction-output-v1.json').read_text())
service=json.loads((D/'service-review-output-v1.json').read_text())
for ref in reconstruction['inputs']+service['inputs']:
    assert pin(ref['path'])==ref
    input_paths.append(ref['path'])
frozen=read('campaign-code/theory428/root/mathematics-review-input-v1.json')
for v in frozen.values():
    if isinstance(v,dict)and set(['path','bytes','sha256'])<=v.keys():assert pin(v['path'])==v
v1=read('campaign-code/theory428/root/proposed-records-v1.json')['records']
v2=read('campaign-code/theory428/root/proposed-records-v2.json')['records']
assert v1==v2[:3]
downloads=json.loads((D/'sources/download-pins-v1.json').read_text())
for row in downloads:
    if row['status']=='retrieved':input_paths.append(row['path'])
sources=[
 dict(id='Milne-JV-2021',url='https://www.jmilne.org/math/xnotes/JVs.pdf',
      exact_read='Theorem5.1 and surrounding Abel/symmetric-power definitions; Theorem6.6, Lemmas6.7-6.9 and Summary6.11; targeted theorem/proof reading, not entire book.',
      application='Canonical theta irreducibility plus product-polarization contradiction; actual rank14 lattice tested separately.',
      authority='Primary theorem checked, receiver application independently reconstructed; foundational theorem not formalized.'),
 dict(id='Milne-CFT-v403',url='https://www.jmilne.org/math/CourseNotes/CFT.pdf',
      exact_read='ChapterII section3 pp77-81, definitions, long exact Tate sequence, Proposition3.1 proof, Lemma3.3, Proposition3.4 proof.',
      application='Six positive cohomological shifts; coinduced actual cover cochains; independent quotient-module norm controls.',
      authority='Exact primary-source theorem/proof read and local adaptation, distinct from actual geometric marking.'),
 dict(id='Milnor-Morse-Theorem7.2',url='https://www.maths.ed.ac.uk/~v1ranick/papers/milnmors.pdf',
      exact_read='Printed39-41 / PDF zero-based21-22: affine CW bound, complex Hessian pairing and Morse-index proof.',
      application='Five-dimensional cochain truncation of actual smooth affine U, followed by top-cochain norm image and Cartan-Leray edge proof.',
      authority='Targeted primary theorem/proof read; Milnor isolated-singularity bouquet theorem remains an inherited named premise.'),
 dict(id='Movasati-1602.06607v4',url='https://arxiv.org/pdf/1602.06607',
      exact_read='Section2 Hodge-period setup and section8 Theorem14/formula30, its normalization, linear-cycle hypothesis and proof reference; surrounding finite-order versus all-order distinction.',
      application='Elementary Griffiths derivative identity rederived for the actual full cycle functional; independent full-F3 cubic executor and character-parity all-order argument.',
      authority='Source theorem is scoped to linear cycles and is not automatically transferred. Its book-length Gauss-Manin proof was not fully audited.'),
 dict(id='Deligne-Hodge',url='https://publications.ias.edu/sites/default/files/hodge.pdf',
      exact_read='Section1 holomorphic Hodge filtration, section2(iii) full exponential-sequence proof of divisor algebraicity.',
      application='LocalF3 frame argument; exceptional H2(-1) and CM degree2 divisor algebraicity.',
      authority='Targeted primary exposition/proof read; no general Hodge conjecture adopted.'),
 dict(id='Wlodarczyk-2005',url='https://www.math.purdue.edu/~wlodarcz/singularities/Resolution.pdf',
      exact_read='Theorem1.0.1 and accompanying functoriality and codimension-one blowup remarks.',
      application='Smooth-centre principalization of actual degree64 rational map base ideal; no unresolved-graph degree shortcut.',
      authority='Primary theorem statement and hypotheses checked; full principalization algorithm proof not re-proved.'),
 dict(id='Nie-blowup',url='https://irma.math.unistra.fr/~lfu/Activities/supporting%20files/Nie_Blow%20up%20formulas%20and%20smooth%20birational%20invariants.pdf',
      exact_read='Formula1.19, Theorem1.20, Proposition3.8 and its proof, algebraic Gysin formula3.9 and adjoining compatibility argument.',
      application='Degree4 exceptional summands, cycle-class compatibility and correction of graph-pullback kernel.',
      authority='Primary formulas and compatibility proof inspected; general foundational blowup theorem remains imported.')]
checks=[
 dict(family='C49-canonical-theta',verdict='PASS-scoped-written-proof',depth='Full candidate proof; exact source anchors; independent actual14 and84 integral direct-sum input verification.',guard='Smooth connected curve and canonical principal polarization essential; product ppav hostile.'),
 dict(family='C49-envelope-and-Prym-quotients',verdict='PASS-independent-reconstruction',depth='18 actual deck matrices, direct subgroup averages, alternative saturation, integral Smith factors, changed markings, local valuations and changed Kummer powers.',guard='Minimal only in declared rational deck algebra; normalized quotients, isogeny product and finite gluing retained.'),
 dict(family='C49-integral-elliptic-maps',verdict='PASS-independent-reconstruction',depth='Transfer-first reconstruction from actual old loops, independent adjoint push, integral Smith and changed source/target markings; six dual coefficients.',guard='Actual98-toE0 only; one of49 differential rows; inherited old-loop comparison is a named premise.'),
 dict(family='octic-integral-norm-lattice',verdict='PASS-scoped-written-proof-with-independent-controls',depth='Full cochain, positive-shift, edge-sequence and Gysin proof reconstructed; seven changed quotient-dual tensor controls.',guard='Cohomology variance, even hypersurface dimension, unnormalized norm, primitive kernel definition and no original24/Pham basis.'),
 dict(family='octic-constant10-curved12',verdict='PASS-independent-mathematics-reconstruction',depth='Full proof and code read; rational and field rank36; independent character-orbit kernel10; full2688-monomial cubic executor at five k values; actual six-plus-four geometry and CM rational descent.',guard='Marked flat classes Hodge along entire germ; not fibrewise uniform rank12, not all octic cohomology. k1,k2 are submitted scope; five numerical branch tests do not imply allk theorem.'),
 dict(family='root-C49-service-and-typed-graph',verdict='PASS-41-independent-guard-checks',depth='Three changed direct maps and changed four-node graph against independently reconstructed matrices;37 hostile API/CLI rejections; full code and budget-unit review.',guard='Arithmetic execution does not prove written geometry; no native execution, learning/generalization or automatic promotion.')]
out=dict(schema='Theory428IndependentRootGeometryReview-v1',status='SEALED-ADVISORY-PASS-WITH-SCOPED-QUALIFICATIONS',
 timestamp_utc=datetime.now(timezone.utc).isoformat(),baseline_commit='461552eed357ac37dc4ba8ce505dac727d006441',
 reviewer_role='Fresh independent skeptical mathematical reviewer',
 owned_path=str(D.relative_to(R)),inputs=[pin(p)for p in sorted(set(input_paths))],
 frozen_v1_hashes_rechecked=True,first_three_v2_records_identical=True,
 source_reading=sources,source_download_receipt=pin(str(D/'sources/download-pins-v1.json')),
 checks=checks,blocking_candidate_flaws_found=[],
 required_scope_qualifications=[
  'The12-dimensional curved result concerns marked flat classes that are Hodge identically on the germ; the central Fermat fibre has the full36-dimensional central algebraic span.',
  'The arithmetic API receipts and the written geometric proof have distinct authority; no executable theorem certification.',
  'The geometry_checked_service_v1.py service was not certified by this service review. Root reports raw-JSON/dependency guards missing; outer registry pinning does not establish direct CLI strictness. A separate v2 wrapper must be reviewed on its own inputs.'],
 independent_new_bounded_observations=[
  'Cubic rank24 also independently holds at k=-1,1/2,3; no universal-k theorem claimed.',
  'Replacing the curved branch by its straight tangent gives rank26 at all five tested k values and rejects V_k.',
  'For a smooth plane cubic complement, odd-dimensional parity yields an actual Z/3 pullback kernel, illustrating why the even-fourfold injectivity argument cannot transfer.'],
 residuals=[
  'Original18/84/134, Work2/poly/object and deRham markings, full144 symmetry, remaining48 differential rows, full period matrix and certified numerical periods.',
  'Global minimal Hodge closure outside the stated deck group algebra.',
  'Original24/Pham integral cohomology coordinates, selected-projector basis, cycle-class normalizations and parameter-monodromy Smith forms.',
  'Expanded native equations for new constant classes, effective degree/multiplicity/denominator bounds, rational field-of-definition descent and Chow equality.',
  'Full foundational theorem verification and formalization; inherited geometric markings and old rank-two branch existence remain named inputs.',
  'Other geometry breadth and wrapper not included in strongest-result review.'],
 effort=dict(estimate_kind='Conservative lower-bound manual effort credit, not an exact timesheet',
             substantive_minutes=18,protected_source_to_execution_minutes=6,
             protected_share_of_credited_effort=1/3,
             protected_outputs=['Positive cohomological shift/top-cochain and Gysin reconstruction with quotient-dual exact controls',
                                'Source-normalized actual F3 residue derivative implementation and all-order character proof',
                                'Resolution/blowup/divisor source application and CM rational-descent reconstruction'],
             excluded_from_credit=['Source retrieval alone','Shared packet propagation','Artifact packaging','Repeated failed harness setup','Candidate volume'],
             native_composition=0,separately_callable_review_programs=3,written_geometric_review=True),
 review_harness_failures='Preserved logs show repaired reviewer setup/type/empty-matrix/serialization errors; no candidate failure is hidden.',
 authority_mutations=0,commits=0,automatic_promotions=0,root_adjudicated=False)
evidence=[]
for name in ['review-derivation-v1.md','reconstruct_v1.py','reconstruction-output-v1.json','reconstruction-run-v7.log',
             'independent-push-matrices-v1.json','cubic_jets_independent_v1.py','independent-cubic-jets-output-v1.json',
             'cubic-jets-run-v2.log','service_review_v1.py','service-review-output-v1.json','service-review-run-v1.log',
             'seal_review_v1.py']:
    evidence.append(pin(str(D/name)))
out['evidence']=evidence
(D/'review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],inputs=len(out['inputs']),evidence=len(evidence),families=len(checks))))
