"""Serialize the main integrator's explicit source-role decisions, not infer them."""
from theory257_adjudication import ROOT,file_sha,install,json_data
import theory266_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import BASELINE,MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,read_json,read_gzip
from theory263_main_bulk_decisions import GROUPS

def build():
    manifest,probe=read_json(MANIFEST),read_json(PROBE);kernels=set(probe['by_kernel']);groups=[]
    for keys,decision,role,argument,debt in GROUPS:
        keys=[k for k in keys if k in kernels]
        if not keys:continue
        if keys==['role-rejection']:
            argument=('The two Work14106 occurrences reference receipt Work14134/Claim187.70; '
              'the two Work16773 occurrences reference16794/196.26; the Work16774 route references16793/196.25. '
              'Actual Work14106/16773/16774 state187.42/196.5/196.6. Reject these five exact bindings, not the mathematical claims.')
        groups.append({'kernel_ids':keys,'decision':decision,'relation_role':role,'argument':argument,'retained_debt':debt})
    groups.append({'kernel_ids':['canonical-native-reveal-history'],'decision':'understood-open-role',
      'relation_role':'bounded-native-reveal-history',
      'argument':'RS-REVEAL-H03 retains ramified carry [0,0,1,0] versus unramified [0,1,0,0]; H05 retains8 versus12 vertices despite equal Betti. These are the specific archived rejections, not fresh execution, general completeness or the prior H07 witness.',
      'retained_debt':['Historical scoped witnesses only.','No current generic receiver instance or new proof.']})
    assert {k for g in groups for k in g['kernel_ids']}==kernels
    explicit=[]
    for r in read_json('theory266-bulk-exception-review.json')['records']:
        assert r['advisory_decision']=='supported-source-role'
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role',
          'relation_role':'individually-interpreted-native-source-role','argument':r['argument'],'retained_debt':r['retained_debt']})
    coords=read_gzip('adjudication/theory266/coordinate-role-decisions-v1.jsonl.gz');assert len(coords)==47
    for r in coords:
        rejected=r['record_id']=='coord-t235-transient-cycle'
        assert r['advisory_decision']==('withheld' if rejected else 'supported-source-role')
        explicit.append({'record_ids':[r['record_id']],
          'decision':'rejected-source-interpretation' if rejected else 'supported-source-role',
          'relation_role':'rejected-historical-coordinate-interpretation' if rejected else 'typed-historical-coordinate-interpretation',
          'argument':('Main rejects modulus/tail/cycle interpretation: source869=11*79 is exhaustive-client census over bases2..12, moduli2..80. Literal coordinate preserved; corrected census has a different carrier. See theory266-coordinate-erratum.md.' if rejected else r['operative_claim']),
          'retained_debt':r['retained_debt']+r.get('advisory_refinements',[])})
    residuals=read_gzip('adjudication/theory266/residual-rule-checks-v1.jsonl.gz');assert len(residuals)==498
    explicit.append({'record_ids':[r['record_id'] for r in residuals],'decision':'understood-open-role',
      'relation_role':'conditional-native-residual-declaration',
      'argument':'Exact native residual declarations retain literal loss, obligation or forbidden-inference polarity. A kernel field need not be linear; zero_means is conditional historical prose, not independently proved iff.',
      'retained_debt':['No residual discharged by source-role review.','Original finite, analytic and geometric obligations remain.']})
    for r in read_json('adjudication/theory266/residual-tail-v1.json')['records']:
        explicit.append({'record_ids':[r['record_id']],'decision':'understood-open-role',
          'relation_role':'individually-interpreted-residual-boundary','argument':r['argument'],'retained_debt':r['retained_debt']})
    paths=[MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,selection.OLD,'theory266-bulk-adjudication.md',
      'theory266-bulk-exception-review.json','theory266-bulk-coordinate-review.json','theory266-bulk-residual-review.json',
      'theory266-bulk-source-review.md','theory266-bulk-source-review.json','theory266-bulk-calibration-inputs.json',
      'adjudication/theory266/coordinate-role-decisions-v1.jsonl.gz','adjudication/theory266/residual-rule-checks-v1.jsonl.gz',
      'adjudication/theory266/residual-tail-v1.json','apoly/theory266_main_bulk_decisions.py',
      'work-14106.md','work-16773.md','work-16774.md','theory266-coordinate-erratum.md','theory266-coordinate-erratum.json']
    install('theory266-bulk-adjudication.json',json_data({'schema':'Theory266MainBulkAdjudication-v1',
      'baseline_commit':BASELINE,'reviewer':'Theory266 main integrator','main_source_review_complete':True,
      'source_role_interpretation_only':True,'calibration_review_complete':True,
      'calibration_review_scope':'208 frozen identity/scope rows and applicable source contracts; not independent theorem proofs',
      'calibration_ids':manifest['calibration_ids'],'automatic_promotions':0,'mathematical_claims_verified':0,'generic_bindings_added':0,
      'input_pins':{p:file_sha(ROOT/p) for p in paths},'family_decisions':groups,'explicit_decisions':explicit}))
    print({'groups':len(groups),'kernels':len(kernels),'explicit_groups':len(explicit)})

if __name__=='__main__':build()
