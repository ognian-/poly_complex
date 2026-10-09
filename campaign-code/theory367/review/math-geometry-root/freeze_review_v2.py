"""Append-only completion of the assigned independent mathematical review."""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json
ROOT=Path(__file__).resolve().parents[4];OWN=Path(__file__).resolve().parent
def pin(p):
    p=Path(p);p=p if p.is_absolute() else ROOT/p;raw=p.read_bytes()
    try:name=str(p.relative_to(ROOT))
    except ValueError:name=str(p)
    return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())
source=ROOT/'campaign-code/theory367/orthogonal/Milnor-source-before-construction-v1.json'
s=json.loads(source.read_text())
for k in ('full_source','selected_span'):
    q=pin(s[k]['path']);assert q['sha256']==s[k]['sha256']
paths=[
 'campaign-code/theory367/orthogonal/Milnor-source-before-construction-v1.json',
 'campaign-code/theory367/orthogonal/Milnor-source-30-88-v1.tex',
 'campaign-code/theory367/orthogonal/native-Milnor-proposal-v1.json',
 'campaign-code/theory367/orthogonal/native-Milnor-proposal-v2.json',
 'campaign-code/theory367/orthogonal/native-Milnor-full-integral-adapter-proof-v1.md',
 'campaign-code/theory367/orthogonal/native_Milnor_flags_v1.py',
 'campaign-code/theory367/orthogonal/native-Milnor-marked-flags-receipt-v1.json',
 'campaign-code/theory367/orthogonal/projective-higher-Nygaard-naturality-refinement-v2.md']
out=dict(schema='Theory367IndependentGeometryRootAdvisoryReview-v2',frozen_utc=datetime.now(timezone.utc).isoformat(),reviewer='/root/t367_skeptic_geometry_root',authoritative=False,root_alone_promotes=True,automatic_promotions=0,extends=pin(OWN/'advisory-packet-v1.json'),assigned_mathematical_review_status='complete',review_open_for_new_Milnor_adapter=False,prior_claims_preserved=True,prior_Nygaard_qualification=dict(status='resolved within actual residue/source guards',refinement=pin(paths[-1]),wall_cases_derived_in=pin(OWN/'advisory-review-addendum-v2.md')),new_advised_acceptance=dict(id='actual-full95-integral-poly-Milnor-ring-embedding',conclusion='accept integral graded unital injective ring map in the explicit degree>=4 quotient',advised_authority='written receiver-local Milnor relations/tame-boundary proof plus independent actual polynomial/unit/flag calculations and reviewed actual source ring',source='actualH*(T4^(3);Z), root79, rank1/4/6/84; beta_vcohomologyduals',target='KM_*(F2(t0,t1,t2,t3))/allhomogeneous degrees>=4',guards=['characteristic2Steinberg integral exterior signs','80actualdistinctmonicirreducibles degree>=2constant1','all15coordinate classes includingunit and80topduals retained','actualfinite-extension andcoordinate valuationflags','targetdegree4ideal essential','choice/root/flags retained','no actual cellular torus-doubling naturality'],falsifiers=['a failed actual prime/unit or signed residue identity','a missing source cup relation','an assertion of the same assignment into untruncatedKM'],residuals=['no general KMsolver/native executable field equality service','no continuous/singular-cochain or Chow/crystalline/metric realization','no field reconstruction/native law-state adapter','no standing Hodge/categorical/condensed discharge'],automatic_promotions=0),new_rejected_overclaims=[dict(id='sameassignment-untruncated-Milnor-ring-map',reason='sourcexi01xi23zero,targetKM4symbol actualcoordinate residue1'),dict(id='Milnor95-actualcellulardoublingnaturality',reason='actualmarktransport on80classes is not scalar8'),dict(id='eighty-independent-Chowcycles',reason='allactualP_vflags have degree(P_v)h0h1h2 inCH((P1)^4)'),dict(id='generalsymbolsolver-from-finiteflags',reason='only suppliedfamily exact valuations arecomputed')],new_proof_and_source_pins=[pin(p) for p in paths]+[pin(s['full_source']['path'])],review_artifact_pins=[pin(p) for p in [OWN/'advisory-review-addendum-v2.md',OWN/'Milnor_independent_v2.py',OWN/'Milnor-independent-receipt-v2.json']],exact_execution_records=[dict(command='/home/ogi-agent/github/poly_complex/campaign-code/theory361/run-python.sh /home/ogi-agent/github/poly_complex/campaign-code/theory367/review/math-geometry-root/independent_controls_v1.py',exit_code=0),dict(command='/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory367/review/math-geometry-root/independent_sage_v1.py',exit_code=0),dict(command='/home/ogi-agent/github/poly_complex/lean-env.sh lake env lean /home/ogi-agent/github/poly_complex/campaign-code/theory367/orthogonal/FiniteKernels.lean',exit_code=0),dict(command='/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory367/review/math-geometry-root/Milnor_independent_v2.py',exit_code=0)],remaining_debts='allbroaderparentresiduals retained fromv1; newactualnativegeometry/same-receiver realization remains pending',training_family_boundary='80primes,84flags,95basisclasses andgeneratedmatrixentries formoneadapterfamily; no countagreement authority')
with (OWN/'advisory-packet-v2.json').open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print('PASS independentreviewv2complete; actualfull95Milnoradapter accepted at guardedreceiver; Nygaardqualificationresolved; rootalonepromotes')
