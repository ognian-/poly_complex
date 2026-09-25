"""Serialize main's read and explicitly adopted source-role judgments."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources
import theory265_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import BASELINE,MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,read_json,read_gzip
from theory263_main_bulk_decisions import GROUPS

def build():
    manifest,probe=read_json(MANIFEST),read_json(PROBE);kernels=set(probe['by_kernel']);groups=[]
    for keys,decision,role,argument,debt in GROUPS:
        keys=[k for k in keys if k in kernels]
        if not keys:continue
        if keys==['role-rejection']:
            argument='P20674 advertises Work16773 but binds Work16794/Claim196.26; P20675 advertises Work16774 but binds Work16793/Claim196.25. Actual Work files link different governance receipts. Reject the bindings, not the underlying mathematical claims.'
        groups.append({'kernel_ids':keys,'decision':decision,'relation_role':role,'argument':argument,'retained_debt':debt})
    groups.append({'kernel_ids':['canonical-native-reveal-history'],'decision':'understood-open-role',
      'relation_role':'bounded-native-reveal-history','argument':'RS-REVEAL-H07 retains the exact finite-lift/infinite-integer obstruction -2/3 not in Z. This is the archived specific witness, not a new execution or a general derived-limit theorem.',
      'retained_debt':['Historical scoped native witness only.','No current generic receiver instance or new proof.']})
    assert {k for g in groups for k in g['kernel_ids']}==kernels
    explicit=[];rows=read_json('theory265-bulk-exception-review.json')['records'];assert len(rows)==62
    special=SnapshotSources();rev='a4721d3c53e75370bde60acd13de7399463d481b';prefix='git:'+rev+':'
    work=special.text(prefix+'work-8904.md');receipt=special.data(prefix+'evidence/Theory162-receiver-packet-v1.json')
    doc=special.text(prefix+'theory162-receiver-packet.md')
    assert '(evidence/Theory162-receiver-packet-v1.json)' in work and receipt['work']==8904
    assert '(theory162-receiver-packet.md)' in work and 'Claim 162.4' in work and 'Claim 162.4.' in doc
    for r in rows:
        if r['record_id']=='P10482':
            assert r['advisory_decision']=='withheld' and r['selected_payload']['evidence']==prefix+'evidence/Theory162-receiver-packet-v1.json'
            arg='Main resolves the relative Work8904 evidence/document hyperlinks within Git revision '+rev+'. Both exact blobs identify Work8904 and Claim162.4. This historical signature role is supported without equating current and old files or stripping the Git qualification; original advisory withholding is retained.'
            debt=['Historical receipt signature only; no theorem reproof, native input or executor.','Relative receiver contract is scoped to its original manuscript.']
        else:
            assert r['advisory_decision']=='supported-source-role';arg=r['argument'];debt=r['retained_debt']
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role','relation_role':'individually-interpreted-native-source-role','argument':arg,'retained_debt':debt})
    coords=read_gzip('adjudication/theory265/coordinate-role-decisions-v1.jsonl.gz');assert len(coords)==47
    for r in coords:
        assert r['advisory_decision']=='supported-source-role'
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role','relation_role':'typed-historical-coordinate-interpretation','argument':r['operative_claim'],'retained_debt':r['retained_debt']})
    residuals=read_gzip('adjudication/theory265/residual-rule-checks-v1.jsonl.gz');assert len(residuals)==499
    explicit.append({'record_ids':[r['record_id'] for r in residuals],'decision':'understood-open-role',
      'relation_role':'conditional-native-residual-declaration',
      'argument':'Exact native residual declarations preserve literal loss, obligation or forbidden-inference polarity. kernel need not be linear; zero_means is conditional historical prose, not an independently proved iff.',
      'retained_debt':['No residual discharged by this source-role review.','Original finite, geometric and analytic receiver obligations remain.']})
    for r in read_json('adjudication/theory265/residual-tail-v1.json')['records']:
        explicit.append({'record_ids':[r['record_id']],'decision':'understood-open-role','relation_role':'individually-interpreted-residual-boundary','argument':r['argument'],'retained_debt':r['retained_debt']})
    paths=[MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,selection.OLD,'theory265-bulk-adjudication.md',
      'theory265-bulk-exception-review.json','theory265-bulk-coordinate-review.json','theory265-bulk-residual-review.json',
      'theory265-bulk-source-review.md','theory265-bulk-source-review.json','theory265-bulk-calibration-inputs.json',
      'adjudication/theory265/coordinate-role-decisions-v1.jsonl.gz','adjudication/theory265/residual-rule-checks-v1.jsonl.gz',
      'adjudication/theory265/residual-tail-v1.json','apoly/theory265_main_bulk_decisions.py',
      'work-16773.md','work-16774.md']
    install('theory265-bulk-adjudication.json',json_data({'schema':'Theory265MainBulkAdjudication-v1',
      'baseline_commit':BASELINE,'reviewer':'Theory265 main integrator','main_source_review_complete':True,
      'source_role_interpretation_only':True,'calibration_review_complete':True,
      'calibration_review_scope':'208 frozen identity/scope rows plus all applicable source-family contracts; not full independent theorem review',
      'calibration_ids':manifest['calibration_ids'],'automatic_promotions':0,'mathematical_claims_verified':0,'generic_bindings_added':0,
      'input_pins':{**{p:file_sha(ROOT/p) for p in paths},**special.pins},'family_decisions':groups,'explicit_decisions':explicit}))
    print({'family_groups':len(groups),'kernels':len(kernels),'explicit_groups':len(explicit),'historical_blob_pins':special.pins})

if __name__=='__main__':build()
