from pathlib import Path
import json,hashlib
from datetime import datetime,timezone

HERE=Path(__file__).resolve().parent
def pin(p):
    b=p.read_bytes()
    return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
author=Path('campaign-code/theory375/analytic')
records=json.loads((author/'scoped-records-v1.json').read_bytes())['records']
pending=json.loads((author/'pending-records-v1.json').read_bytes())['records']
review=json.loads((HERE/'receiver-guard-review-v1.json').read_bytes())
independent=json.loads((HERE/'independent-checks-v1.json').read_bytes())
assert len(records)==14 and len(pending)==21 and review['receiver_bindings']==853
advisory={
 'schema':'Theory375FreshSkepticalAnalyticAdvisory-v1',
 'campaign':'Theory375','role':'fresh skeptical independent analytic/source receiver review',
 'utc':datetime.now(timezone.utc).isoformat(),'status':'PASS','blocking':[],
 'root_sole_authoritative_admission':True,'automatic_promotions':0,'native_ports':0,
 'all15_standing_hard_gates_open':True,'broader_parent_closures':0,
 'author_advisory':pin(author/'advisory-v1.json'),'author_seal':pin(author/'seal-v1.json'),
 'independent_written_reconstruction':pin(HERE/'independent-mathematical-review-v1.md'),
 'own_independent_exact_checks':pin(HERE/'independent-checks-v1.json'),
 'full_receiver_guard_conservation_review':pin(HERE/'receiver-guard-review-v1.json'),
 'all_scoped_claim_recommendations':[
   {'id':r['id'],'disposition':'ACCEPT in exact declared receiver with literal guards and remaining operands, subject to root reconstruction/admission.',
    'authority':'independently reconstructed written receiver-local proof with exact controls; conditional source-convention imports distinct; no formal analytic proof/native port.'}
   for r in records],
 'all_pending_question_recommendations':[
   {'id':r['id'],'disposition':'RETAIN pending with literal guards; consume supplied inputs without closing broader parents.'}
   for r in pending],
 'publication_qualifications':[
   {'id':'base-optimum-is-now-supplied','binding':'t375-analytic-free-sharp-normal-density',
    'requirement':'Qualify early generic Optimal reset residual as optimal WHOLE joint reset/entropy/complete-LSI debt. The later exact BASE beta optimum is supplied; preserve sealed chronology and append the changed interpretation.'},
   {'id':'late-native-fine-period-inputs','binding':'t375-analytic-flat-power-normal-geometry',
    'requirement':'Consume later integral/geometry signed all-n cellular and physical fine-period-square producers. Keep original history/Fermat/fullmetric/original81 observer debt. Earlier missing-native statements are chronology, not operative absence after those new inputs.'}
 ],
 'exact_local_completion_recommendations':[
   {'facet_id':'t374-frontier-free-radial-resolvent-sharper-Gamma-reset','local_parent_bindings':6,
    'recommendation':'Completed LOCAL question: independently reconstructed adjacency recurrence/spectrum, all density boundaries, r=e^-4 trace/floor, whole Levy[4,5] normalization and same-reference complete entropy comparison answer original prospective probe.',
    'broader_parent_test_closed':False,
    'still_pending':'Optimal wholejoint constant/completeLSI, Nielsen/ordered history/original81 and native initializer/physical RDIC interfaces.'},
   {'facet_id':'t374-prospective-seam-compatible-period-retaining-orbit-state','local_parent_bindings':5,
    'recommendation':'Completed LOCAL selected-orbit question: actual face-average readout, all85 linear periods, exact trace/lower/G81/fullB reference, matched-seam H1/radial map, exact L2 approximation and necessary energy blowup supplied.',
    'broader_parent_test_closed':False,
    'still_pending':'Allinput period-preserving channel, original81/Fermat/forcing/history/fullmetric/native entropy/core bridge.'}
 ],
 'source_review_extent':'Fresh selected primary clauses for all twelve literal actions, primary recurrence Lemma2.1, Source45 positivity/common-Dirac composition proofs and Source38 leading constants; designated full-source/dependency proofs remain debt, no source theorem promoted.',
 'coverage_authority':'ALL853 old guards/remaining operands/current context hashes and17 parent questions/tests directly checked. All228 individual proposals read; they remain guarded prospective applications when the actual original producer is absent. Count integrity alone does not prove mathematics.',
 'source_phase':'Initial actual recurrence exposure precedes its constructor; bulk245 source queries precede final pertinence, not every preliminary TSV proposal. Final1026 v2 inputs/pins verified. Historical889 stale pins and later primary reads remain separately qualified.',
 'trajectory_review':{'canonical_export_inspected':pin(author/'trajectory-contribution-v1.json'),
   'training_effective_sample_size':0,'training_performed':False,'RL_readiness_gate':False,
   'companions_independent_samples':False,'learned_gain_claimed':False,
   'temporal_and_lineage_holdouts':'No fit/no score claimed in author lane; root recurring policy lane owns bounded evaluation.',
   'authority':'Exported useful partial/hostile families do not prove claims or admit atlas actions.'},
 'strongest_successor':'Exact wholejoint reset/entropy comparison and marked native state/history/choice fibre, continuous cusp producer physical/Mellin/TV/native operation certificates, and contact curvature/native state plus common relative-B Dirac interfaces.'}
(HERE/'finaladvisory-v1.json').write_text(json.dumps(advisory,indent=2)+'\n')
owned=[p for p in HERE.iterdir() if p.is_file() and p.name!='seal-v1.json']
seal={'schema':'Theory375FreshSkepticalAnalyticSeal-v1',
      'utc':datetime.now(timezone.utc).isoformat(),'advisory':pin(HERE/'finaladvisory-v1.json'),
      'artifact_pins':[pin(p) for p in sorted(owned)],'status':'PASS','blocking':[],
      'automatic_promotions':0,'native_ports':0,'root_sole_authoritative_admission':True,
      'append_only':'Preserve v1 review/controls; subsequent corrections require a new addendum/version.'}
(HERE/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print(json.dumps({'advisory':pin(HERE/'finaladvisory-v1.json'),'seal':pin(HERE/'seal-v1.json'),'status':'PASS'},indent=2))
