"""Serialize main decisions after the documented source-role reading.

Not a classifier and not theorem validation. Fixed known contracts only.
"""
from theory257_adjudication import ROOT, file_sha, install, json_data
import theory264_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import BASELINE, MANIFEST, RECORDS, PROBE, CHECKS, EXCEPTIONS, read_json, read_gzip
from theory263_main_bulk_decisions import GROUPS


def build():
    manifest, probe = read_json(MANIFEST), read_json(PROBE)
    kernels = set(probe['by_kernel']); groups=[]
    for keys, decision, role, argument, debt in GROUPS:
        keys = [k for k in keys if k in kernels]
        if not keys: continue
        if keys == ['role-rejection']:
            argument = ('T187-ROUTE-WORK-14110 binds Work14274/Claim187.210 instead; '
                't187-e-work-14174 binds Work14276/Claim187.212 instead. '
                'Reject those exact source links while retaining both sides; not a theorem refutation.')
        groups.append({'kernel_ids':keys,'decision':decision,'relation_role':role,
            'argument':argument,'retained_debt':debt})
    groups.append({'kernel_ids':['canonical-native-reveal-history'],
        'decision':'understood-open-role','relation_role':'bounded-native-reveal-history',
        'argument':'Exact reveal query/witness/verdict joins for RS-REVEAL-H01 and H06 preserve the addressed subdivision and sign-holonomy controls, not universal reconstruction or current execution.',
        'retained_debt':['Historical bounded native witnesses only.','No generic record-to-port binding or new proof.']})
    assert {k for g in groups for k in g['kernel_ids']} == kernels
    explicit=[]
    exceptions=read_json('theory264-bulk-exception-review.json')['records']
    assert len(exceptions)==43 and all(r['advisory_decision']=='supported-source-role' for r in exceptions)
    for r in exceptions:
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role',
            'relation_role':'individually-interpreted-native-source-role','argument':r['argument'],
            'retained_debt':r['retained_debt']+['No theorem reproof or executable binding.']})
    coordinates=read_gzip('adjudication/theory264/coordinate-role-decisions-v1.jsonl.gz')
    assert len(coordinates)==47
    for r in coordinates:
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role',
            'relation_role':'typed-historical-coordinate-interpretation','argument':r['operative_claim'],
            'retained_debt':r['retained_debt']})
    residuals=read_gzip('adjudication/theory264/residual-rule-checks-v1.jsonl.gz')
    assert len(residuals)==498
    explicit.append({'record_ids':[r['record_id'] for r in residuals],
        'decision':'understood-open-role','relation_role':'conditional-native-residual-declaration',
        'argument':'Exact source-local residual declarations retain the named loss, obligation or forbidden inference. kernel need not be linear; zero_means is literal historical prose, not a newly proved iff or vanishing.',
        'retained_debt':['No residual discharged or native witness supplied by this review.','Finite and conditional receiver bounds remain.']})
    for r in read_json('adjudication/theory264/residual-tail-v1.json')['records']:
        explicit.append({'record_ids':[r['record_id']],'decision':'understood-open-role',
            'relation_role':'individually-interpreted-residual-boundary',
            'argument':r['argument'],'retained_debt':r['retained_debt']})
    paths=[MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,selection.OLD,
        'theory264-bulk-adjudication.md','theory264-bulk-exception-review.json',
        'theory264-bulk-coordinate-review.json','theory264-bulk-residual-review.json',
        'adjudication/theory264/coordinate-role-decisions-v1.jsonl.gz',
        'adjudication/theory264/residual-rule-checks-v1.jsonl.gz',
        'adjudication/theory264/residual-tail-v1.json','apoly/theory264_main_bulk_decisions.py']
    install('theory264-bulk-adjudication.json',json_data({
        'schema':'Theory264MainBulkAdjudication-v1','baseline_commit':BASELINE,
        'reviewer':'Theory264 main integrator','main_source_review_complete':True,
        'source_role_interpretation_only':True,'calibration_review_complete':True,
        'calibration_review_scope':'all208 identity/scope rows plus applicable shared source contracts, not full independent theorem review',
        'calibration_ids':manifest['calibration_ids'], 'automatic_promotions':0,
        'mathematical_claims_verified':0,'generic_bindings_added':0,
        'input_pins':{p:file_sha(ROOT/p) for p in paths},
        'family_decisions':groups,'explicit_decisions':explicit}))

if __name__=='__main__':build()
