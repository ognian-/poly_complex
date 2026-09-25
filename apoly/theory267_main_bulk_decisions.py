"""Serialize root's explicit final-frame source-role adjudication."""
from theory257_adjudication import ROOT,file_sha,install,json_data
import theory267_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import BASELINE,MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,read_json,read_gzip
from theory263_main_bulk_decisions import GROUPS

def build():
    manifest,probe=read_json(MANIFEST),read_json(PROBE);kernels=set(probe['by_kernel']);groups=[]
    for keys,decision,role,argument,debt in GROUPS:
        keys=[k for k in keys if k in kernels]
        if not keys:continue
        if keys==['role-rejection']:
            argument=('The T182 route and edge address Work12797/182.13 but reference12959/182.175; '
              'T172 edge addresses10619/172.171 but references10607/172.159; '
              'T187 node14110/187.46 references14274/187.210; T196 node16773/196.5 references16794/196.26. '
              'Reject these five exact occurrence bindings, not their mathematical claims.')
        groups.append({'kernel_ids':keys,'decision':decision,'relation_role':role,'argument':argument,'retained_debt':debt})
    assert {k for g in groups for k in g['kernel_ids']}==kernels
    explicit=[]
    for r in read_json('theory267-bulk-exception-review-v2.json')['records']:
        rejected=r['record_id']=='T172-ROUTE-WORK-10619'
        assert r['advisory_decision']==('withheld-source-binding' if rejected else 'supported-source-role')
        explicit.append({'record_ids':[r['record_id']],
          'decision':'rejected-source-binding' if rejected else 'supported-source-role',
          'relation_role':'rejected-historical-source-binding' if rejected else 'individually-interpreted-native-source-role',
          'argument':r['argument'],'retained_debt':r['retained_debt']})
    coords=read_gzip('adjudication/theory267/coordinate-role-decisions-v1.jsonl.gz');assert len(coords)==44
    for r in coords:
        assert r['advisory_decision']=='supported-source-role'
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role',
          'relation_role':'typed-historical-coordinate-interpretation','argument':r['operative_claim'],
          'retained_debt':r['retained_debt']+r.get('advisory_refinements',[])})
    residuals=read_gzip('adjudication/theory267/residual-rule-checks-v1.jsonl.gz');assert len(residuals)==490
    explicit.append({'record_ids':[r['record_id'] for r in residuals],'decision':'understood-open-role',
      'relation_role':'conditional-native-residual-declaration',
      'argument':'Exact native residual declarations retain literal loss, obligation or forbidden-inference polarity. A kernel field need not be linear; zero_means remains conditional historical prose, not a newly proved iff.',
      'retained_debt':['No residual discharged by source-role review.','Original finite, analytic and geometric obligations remain.']})
    assert read_json('adjudication/theory267/residual-tail-v1.json')['records']==[]
    paths=[MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,selection.OLD,'theory267-bulk-adjudication.md',
      'theory267-bulk-exception-review-v2.json','theory267-bulk-coordinate-review.json','theory267-bulk-residual-review.json',
      'theory267-bulk-source-review.md','theory267-bulk-source-review.json','theory267-bulk-calibration-inputs.json',
      'adjudication/theory267/coordinate-role-decisions-v1.jsonl.gz','adjudication/theory267/residual-rule-checks-v1.jsonl.gz',
      'adjudication/theory267/residual-tail-v1.json','apoly/theory267_main_bulk_decisions.py',
      'work-10619.md','work-12797.md','work-14110.md','work-16773.md']
    install('theory267-bulk-adjudication.json',json_data({'schema':'Theory267MainBulkAdjudication-v1',
      'baseline_commit':BASELINE,'reviewer':'Theory267 main integrator','main_source_review_complete':True,
      'source_role_interpretation_only':True,'calibration_review_complete':True,
      'calibration_review_scope':'208 frozen compact identity/scope rows and applicable source contracts; not independent theorem proofs',
      'calibration_ids':manifest['calibration_ids'],'automatic_promotions':0,'mathematical_claims_verified':0,'generic_bindings_added':0,
      'input_pins':{p:file_sha(ROOT/p) for p in paths},'family_decisions':groups,'explicit_decisions':explicit}))
    print({'groups':len(groups),'kernels':len(kernels),'explicit_groups':len(explicit)})

if __name__=='__main__':build()
