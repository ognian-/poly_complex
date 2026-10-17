"""Freeze the new Appendix-C implementation and its separately estimated effort."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib,json
D=Path(__file__).resolve().parent
repo=D.parents[2]
def pin(path):
    path=Path(path)
    if not path.is_absolute():path=repo/path
    b=path.read_bytes()
    try:name=str(path.relative_to(repo))
    except ValueError:name=str(path)
    return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
effort=dict(schema='Theory430RootReviewerIncrementalEffort-v1',
    scope='New Appendix-C polynomial-ideal implementation and prototype/admission review after final-effort-v1; increment only.',
    previous_receipt=pin(D/'final-effort-v1.json'),
    additional_research_and_review_minutes_estimate=10,
    additional_protected_new_paper_to_execution_minutes_estimate=4,
    breakdown=[
        dict(category='New literal Appendix-C polynomial implementation, universal substitution, saturation construction and corrected generators',minutes_estimate=4,protected_minutes=4),
        dict(category='Primary-source visual transcription assessment and mathematical interpretation',minutes_estimate=2,protected_minutes=0),
        dict(category='Current admission review and independent existing-prototype coefficient verification',minutes_estimate=2,protected_minutes=0),
        dict(category='Evidence/advisory writing and coordination',minutes_estimate=2,protected_minutes=0)],
    cumulative_entire_assignment_minutes_estimate=40,
    cumulative_protected_minutes_estimate=7,
    estimate_not_measured_wall_clock=True,
    no_doublecount='The prior final-effort-v1 remains 30 total / 3 protected. Only this 10 / 4 increment is additive. Do not add superseded provisional estimates.',
    protected_boundary='Only actual new executable Appendix-C mechanism construction is eligible. Reading, written comparison, independent review of an existing producer, coordination and receipt writing receive zero protected credit.',
    receipt_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0)
(D/'incremental-effort-v1.json').write_text(json.dumps(effort,indent=2)+'\n')
evidence_names=['dgr_appendix_equations_v2.py','dgr-appendix-execution-output-v2.json',
 'dgr_appendix_saturation_v1.py','dgr-appendix-saturation-output-v1.json',
 'dgr_prototype_scope_v1.py','dgr-prototype-independent-scope-v1.json',
 'dgr-prototype-changed-request-v1.json','dgr-prototype-changed-stdout-v1.json',
 'DGR-appendix-page-19-v1.png','DGR-appendix-page-20-v1.png']
admission_names=['mathematical-adjudication-v1.json','receiver-qualifications-v1.json',
 'source-normalization-admission-v1.json','checked-service-contracts-v1.json']
advisory=dict(schema='Theory430IndependentDGRAppendixAdvisory-v1',
    status='RECOMMEND-SCOPED-ADMISSION-WITH-SATURATION-CORRECTION',
    reviewer='t430_review_root',root_adjudicated=False,automatic_promotions=0,
    primary_source=dict(title='Semmel and van Straten, An abelian surface with (1,6)-polarization, arXiv1211.6200v2',
       body=pin('/tmp/poly-theory430-sources/DGR-surface.pdf'),
       windows=['Printed2983: four cubics/six quartics and Hilbert series claim.','Printed2990-2991, AppendixC: visually read literal equations; this execution specializes a=0.']),
    admissions_review=dict(inputs=[pin(repo/'campaign-code/theory430/root'/n)for n in admission_names],
       decision='Current DGR admission preserves source-scoped abstract geometry, exact corrected sections and specialized Wronskians. No DGR service/native constructor is registered. No mathematical scope escalation found.',
       required_append_only_update='Attach this completion and correction with precedence over the old transcribe-AppendixC residual. Do not rewrite the frozen producer or source claims.'),
    exact_results=[
       dict(id='appendix-universal-identities',authority='independent exact polynomial computation',claim='All four printed cubics and six printed quartics vanish identically under z_i=phi_i, h=H, g=G at a=0; no numerical point sampling.'),
       dict(id='two-specialized-projective-ideals',authority='independent exact ideal computation',fibres=[[1,1],[2,5]],claim='Each literal ideal has affine-cone dimension3, projective dimension2, degree12 and Hilbert polynomial6t^2. The printed ideal is not saturated.'),
       dict(id='irrelevant-torsion-classification',authority='independent exact ideal computation',fibres=[[1,1],[2,5]],claim='I:(z0,...,z5)^infinity equals I:z0^infinity. HS(R/I)-HS(R/Isat)=t^4. The missing degree4 class is killed by every coordinate. Thus the discrepancy is one-dimensional irrelevant torsion at the cone vertex, not an extra projective component.'),
       dict(id='corrected-four-cubics-six-quartics',authority='independent exact construction',fibres=[[1,1],[2,5]],claim='The24 coordinate multiples of the four cubics are independent. Printed quartics #1,#2,#4,#5,#6 raise degree4 rank to29; printed #3 is redundant modulo these preceding generators. Replace #3 by the explicit missing quartic: degree4 rank30 and the corrected ten-generator ideal is exactly Isat. Its Hilbert series equals the source printed series.',
            exact_polynomials=pin(D/'dgr-appendix-saturation-output-v1.json')),
       dict(id='prototype-changed-fibre',authority='independent exact verification of existing producer',fibres=[[-1,3]],claim='Three fresh G-flow pairs produce coefficient certificates; independent source-transcribed equations with opposite variable/monomial order verify all three remainders as zero. This is one unregistered callable prototype, not a new registered service or native construction.')],
    source_hilbert_series='(1+3t+6t^2+6t^3-3t^4-3t^5+2t^6)/(1-t)^3',
    mathematical_interpretation='The source polynomial ideal requires saturation (or the explicit replacement quartic) on these two fibers to have its stated homogeneous Hilbert series. Proj(I)=Proj(Isat), so this does not by itself contradict the source projective surface or abstract abelian-surface theorem.',
    limits=['No independent proof of smoothness, primeness, equality with the closure of the parametrized affine image, or the polarized marking is supplied by the Hilbert/saturation calculation.',
       'The universal vanishing statement is at a=0 and all h=H,g=G; the corrected saturated ideals are constructed only at the two declared fibers.',
       'No claim that the new missing-quartic formulas work uniformly at all parameters, or at a nonzero deformation parameter.',
       'The section constructor retains source Laurent membership and source smoothness inputs; the exact quotient certificates do not replace these geometric hypotheses.',
       'No general Hodge advance or literal original-CM3-to-DGR equation/marking comparison follows from these computations.'],
    continuity=dict(local_completion='The a=0 AppendixC transcription and direct polynomial execution can be marked complete with this explicit saturation qualification. The old unqualified transcribe-AppendixC residual is superseded only at this narrow scope.',
       remaining=['Construct and classify a uniform corrected saturated ideal over the smooth h,g parameter locus, with exceptional cases retained.',
          'Independently compare the saturated ideal to the actual projective closure and verify the required geometric hypotheses if promoting beyond source-scoped use.',
          'Produce the literal coordinate and integral-polarized marking comparison from the original carrier to DGR.',
          'A later campaign may register a guarded section/ideal constructor after independent receiver-local admission.']),
    evidence=[pin(D/n)for n in evidence_names],
    preserved_failures=[dict(path='campaign-code/theory430/review-root/dgr-appendix-run-v1.log',description='Reviewer transcription runner initially had a Python conditional-expression spacing syntax error; no mathematical result was produced. v2 corrects it and preserves the original.')],
    effort=pin(D/'incremental-effort-v1.json'))
(D/'appendix-advisory-v1.json').write_text(json.dumps(advisory,indent=2)+'\n')
md='''# DGR Appendix C: independent execution and saturation correction

All ten printed Appendix-C equations pass universal substitution at `a=0`:
`z=phi`, `h=H`, `g=G`. On both `(h,g)=(1,1)` and `(2,5)`, they define a
projective ideal of dimension two, degree twelve and Hilbert polynomial `6t^2`.
The literal homogeneous ideal has a small defect: it is not saturated, and its
Hilbert series exceeds the printed source series by exactly `t^4`.

The saturation by the irrelevant ideal equals saturation by `z0`. The missing
quartic is outside the printed ideal, while all six coordinate multiples lie
inside it. This is one-dimensional irrelevant torsion at the cone vertex;
it produces no additional projective component. `Proj(I)=Proj(Isat)`.

The four cubics have 24 independent coordinate multiples. The six printed
quartics add only five dimensions: quartic number 3 is redundant modulo the
preceding generators. Replace it with the explicitly computed missing quartic.
The resulting four cubics and six quartics generate the saturation exactly and
recover the printed Hilbert series
`(1+3t+6t^2+6t^3-3t^4-3t^5+2t^6)/(1-t)^3`.
Both complete corrected generator lists, rank traces and exact missing
quartics are in `dgr-appendix-saturation-output-v1.json`.

The current DGR mathematical/source/service admissions keep the right authority
boundaries. I also tested the unregistered section constructor on fresh fiber
`(-1,3)` for three G-flow pairs. Using the independently transcribed source
equations and a different monomial order, all returned coefficient identities
reduce to zero. This prototype adds zero registered services or native actions.

The narrow `a=0` transcription/execution obligation is now complete. The source
ideal correction should be appended with explicit precedence over the older
transcription residual. Uniform parameter formulas, smoothness and image
identification, and the literal original integral marking remain separate
pending obligations. These calculations alone do not disprove the abstract
source surface theorem or prove those stronger geometric claims.

This follow-up adds an estimated 10 substantive/review minutes, of which 4 are
actual new Appendix-C mechanism implementation. This is additive to the prior
30/3 final receipt: cumulative 40 total and 7 protected minutes. Existing-producer
review, source reading and reporting receive no protected credit. These are
estimates, not measured active-time telemetry.

The JSON advisory pins the primary source, rendered Appendix pages, implementation,
outputs, checked admissions and the incremental effort receipt. No authoritative
repository records or producer files were changed by this reviewer.
'''
(D/'appendix-advisory-v1.md').write_text(md)
print('FROZEN',pin(D/'appendix-advisory-v1.json'))
