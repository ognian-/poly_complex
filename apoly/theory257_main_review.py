"""Publish authored Theory257 calibration notes with exact occurrence pins.

The prose judgments are manually authored in theory257-main-calibration.md.
This tool only checks their frozen allocation and adds reproducible source
locators. It does not infer a theorem or delegate authority to a status string.
"""
import re
from pathlib import Path
from theory257_adjudication import ROOT, selected, file_sha, digest, install, json_data
from theory257_interfaces import read_source


SOURCE_ARGUMENTS = {
 'P186':['apoly/derived_behavior_carrier_schema.py','apoly/derived_formal_fold_atlas_grammar.py'],
 'P198':['normalization-obstruction-theorem.md','theory257-portable-kernels.md'],
 'P292':['apoly/nonconjugate_multiplihedron_grammar.py'],
 'P844':['monk-chevalley-bruhat-rule.md'],
 'P1046':['exceptional-p1-coefficient-recovery.md','theory257-portable-kernels.md'],
 'P1419':['work-2456.md'], 'P1460':['work-2487.md'], 'P1555':['work-2571.md'],
 'P2012':['theory120-cycle-relift.md','theory257-portable-kernels.md'],
 'P2213':['theory122-formal-core.md'], 'P3247':['theory134-lorentzian-lab-contract.md'],
 'P3452':['theory135-symmetry-module-sieve.md'],
 'P3943':['theory139-continuous-nonanalytic-Mahler-tail.md'],
 'P4735':['theory144-single-graph-cap-no-go.md'],
 'P5057':['theory145-harmonic-rose-fold.md'],
 'P6238':['apoly/theory149_interactions.py','theory149-interaction-calculus-panel.json','theory257-portable-kernels.md'],
 'P9432':['theory160-a2-wd-client-theorem.md'],
 'P9559':['theory160-proof-route-ledger.md'],
 'P12457':['theory167-search-controller-holdout.md'],
 'P15969':['theory181-publication-negative-ledger.md'],
 'P17530':['theory187-free-filler-separator.md'],
 'P19770':['theory193-canonical-unsigned-residual.md'],
 'P20842':['theory196-choice-representation-cost.md'],
 'P22041':['theory199-integer-real-separation.md'],
 'P33670':['theory229-DB_named_HC0-typing-atlas.md'],
 'P34949':['theory230-synthesis_publication-reconstruction-verification.md'],
 'P38454':['theory235-synthesis_publication-frontier.md'],
 'P38812':['theory236-holdouts-residual-verification.md'],
 'P39815':['theory237-prospective_deck-result.md'],
 'P40575':['theory238-four_heads-reconstruction-atlas.md'],
 'P41761':['theory239-categorical_sources-relation-verification.md'],
 'P43115':['theory240-benchmark_halo-object-verification.md'],
 't118-work-3095':['work-3095.md','apoly/theory118_incidence.py'],
 't128-work-3745':['theory128-stabilizers-and-invariants.md'],
 't129-work-3854':['theory129-factorization-index-two-defect.md'],
 't131-work-4021':['theory131-toric-multiV-theorem.md'],
 't134-work-4360':['theory134-Hopf-link-carrier.md'],
 't145-work-5817':['theory145-integral-Weyl-descent-no-go.md'],
 't145-object-29':['apoly/theory145_atlas.py'],
 't147-result-12':['theory147-observed-curvature-identity.md','theory257-portable-kernels.md'],
 't151-work-6913':['theory151-septic-primitive-dimension.md'],
 't167-result-21-weightedtreesemantics':['theory167-tree-exact-weighted-evaluation.md','apoly/theory167_catalog.py'],
 't175-work-11058':['theory175-transition-invertibility.md'],
 't188-work-14323':['theory188-fifth-cyclic-source-scope.md'],
 't189-work-14600':['theory189-blindness-witness.md'],
 't192-work-15611':['theory192-lucas-residual-ledger.md'],
 't196-work-16947':['theory196-elliptic-ns-swap.md'],
 't200-work-18083':['theory200-circle-fourier-symbol-guard.md'],
 't202-work-19322':['theory202-independent-reconstruction-verification.md'],
 't204-work-19785':['theory204-independent-reconstruction.md'],
 't205-work-19818':['theory205-diamond-rank-verification.md'],
 't208-work-20396':['theory208-rotation-connectivity-atlas.md'],
 't211-coordinate-coord-t211-collision-kernel':['theory211-collision-kernel.md'],
 'dcc-Hall':['hall-farkas-receiver-theorem.md','theory257-portable-kernels.md'],
 'eag-P824':['pagewise-spectral-visibility-sieve.md'],
 'ncd-p1093':['root-stack-cotangent-inertia.md'],
 'va-p1181':['isotropy-section-carry-cocycle.md'],
 'nA11':['work-1177.md'], 'ccpA077':['work-1455.md'],
 'eppA077':['work-1482.md','equivariant-painted-prism-verdict.md'],
 'krr-e006':['relational-residual-transfer-theorem.md','theory257-portable-kernels.md'],
 'rwt-e034':['cross-lineage-relative-completion.md'],
 'rh-e-work-2445':['work-2445.md'],
}

SEMANTIC_ROLES = {
 'P186':'carrier-schema', 'P198':'affine-obstruction-recipe',
 'P292':'open-coefficient-horn', 'P844':'finite-Schubert-recipe',
 'P1046':'finite-coefficiented-chain-retraction',
 'P2012':'conditional-cycle-lift-groupoid', 'P6238':'conditional-chain-map-recipe',
 'P22041':'grading-observer-separation', 't147-result-12':'observer-identity',
 't145-object-29':'concept-reference',
 't167-result-21-weightedtreesemantics':'finite-weighted-tree-semantics',
 't169-lane-semistable':'lane-reference',
 't211-coordinate-coord-t211-collision-kernel':'finite-coordinate-copy',
 't221-client-synthesis':'mixed-authority-synthesis-reference',
 't252-coord-w33-normalizer':'finite-coordinate-reference',
 'n-root-Cambrian-network':'concept-reference', 'dcc-Hall':'positivity-obstruction-recipe',
 'eag-P824':'filtered-observer-sieve', 'tok-query-tok01':'prospective-question',
 'cnl-legacy-p185':'exact-legacy-sort-reference', 'ncd-p1093':'local-characteristic-chart',
 'va-p1181':'finite-section-cocycle', 'wcs-query-wcs19':'prospective-question',
 'a48':'nonoperative-observer-association', 'nA11':'guarded-associahedral-series-recipe',
 'ccpA077':'synthesis-provenance', 'eppA077':'conditional-enrichment-reference',
 'krr-e006':'corrected-lax-relational-transfer', 'rwt-e034':'conditional-conservative-completion',
 'rh-e-work-2445':'statistical-pilot-registration', 'rh-e-residual-06':'open-obligation-incidence',
}


def build():
    import json
    note_path='theory257-main-calibration.md'
    notes={}
    for number,line in enumerate((ROOT/note_path).read_text().splitlines(),1):
        match=re.fullmatch(r'\| ([^|]+) \| (.+) \|',line)
        if match and match[1] not in ['ID']:
            notes[match[1]]=(match[2],number)
    manifest=json.loads((ROOT/'adjudication/theory257/selection-manifest-v1.json').read_text())
    wanted=set(manifest['calibration_ids'])
    rows=[r for r in selected() if r['record_id'] in wanted and r['collection'] in ['nodes','edges','grammar']]
    assert len(rows)==96 and set(notes)=={r['record_id'] for r in rows}
    out=[]
    for r in rows:
        rid=r['record_id']; p=r['payload']; note,line=notes[rid]
        ref={k:r['source_address'][k] for k in ['path','sha256']}
        ref.update(r['source_locator']); ref['record_id']=rid
        assert digest(read_source(ROOT,ref))==r['payload_sha256']
        sources=[{'path':x,'sha256':file_sha(ROOT/x)} for x in SOURCE_ARGUMENTS.get(rid,[])]
        sources.append({'path':note_path,'sha256':file_sha(ROOT/note_path),'line':line})
        role=SEMANTIC_ROLES.get(rid, 'archival-'+r['collection']+'-receipt')
        out.append({'id':rid,'record_id':rid,'collection':r['collection'],'stratum':r['stratum'],
          'source_ref':ref,'payload_sha256':r['payload_sha256'],
          'relation_role':role,'disposition':'manually-adjudicated-meaning-and-scope',
          'operative_claim':note,'authority':'main-reviewed interpretation; inherited source authority not upgraded',
          'reviewed_by':'Theory257 main agent','evidence':sources,'relation_kinds':[role],
          'mathematical_claim_verified':False,
          'mathematical_proof_receipt':'separate portable-kernel/formal/finite receipt where explicitly linked',
          'source_declared_authority':p.get('authority',p.get('status',p.get('strength','undeclared'))),
          'executable':False,'automatic_promotions':0})
    install('theory257-main-calibration.jsonl',(''.join(json.dumps(x,sort_keys=True)+'\n' for x in out)).encode())
    install('adjudication/theory257/main-calibration-receipt-v1.json',json_data({
       'reviewed_records':96,'collections':{'nodes':32,'edges':32,'grammar':32},
       'notes_sha256':file_sha(ROOT/note_path),'rows_sha256':file_sha(ROOT/'theory257-main-calibration.jsonl'),
       'authority':'exact publication of authored judgments, not automated mathematical verification',
       'automatic_promotions':0}))
    return out


if __name__=='__main__': print(len(build()))
