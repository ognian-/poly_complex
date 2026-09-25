"""Serialize explicit MAIN adjudications after source-contract reading.

This is not an automatic semantic classifier. The fixed kernel groups and
source-specific 47+47 contracts were read by the main integrator. No unmatched
row is inferred from a title, score or passing flag. Changing this allocation
requires a new main decision.
"""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory263_bulk_selection import BASELINE,MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,read_json,read_gzip

GROUPS=[
(['canonical-explicit-cast-rejection'],'understood-open-role','retained-explicit-cast-rejection',
 'The native source records an explicitly rejected typed cast. Its addressed operands and refusal are retained; no identification is inferred from similar observers or adjacent labels.',
 ['Historical scoped rejection, not a universal impossibility theorem.','Reopening requires a new guarded receiver-local construction.']),
(['T257-role-candidate-history-T110','T257-role-candidate-history-T111',
 'T257-role-candidate-history-T112','T257-role-candidate-history-T113',
 'T257-role-feature-cover-history','bivariant-reflection-history',
 'canonical-five-state-typed-search-history','canonical-query-review-history',
 'early-heldout-validation-source-role','early-heuristic-obligation-history',
 'early-hostile-source-role','early-native-adjudication-source-role',
 'early-reflection-candidate-source-role','early-rule-schema-source-role',
 'residual-relift-frozen-typed-attempt','valuation-coset-score-free-classifier',
 'valuation-coset-tag-proposal','valued-apartment-score-free-classifier',
 'valued-apartment-signature-proposal','witt-cech-score-free-classifier',
 'witt-cech-signature-proposal'],
 'understood-open-role','bounded-query-history',
 'Exact query/candidate operands, loop indices, suffixes, native branch outcomes and projected payload identify a bounded history. A suffix does not establish the base initial sort; feature unions do not establish same-carrier compatibility. Saved successful or rejected labels retain their historical scope, not fresh execution.',
 ['No theorem inferred from score/status or repeated companions.','No current complete route or input binding.']),
(['T257-role-early-work-registration','T257-role-ledger-grammar-declaration',
 'T257-role-middle-work-state','T257-role-native-client-registration',
 'T257-role-native-sidecar-history','T257-role-native-source-history',
 'T257-role-phase-summary-declaration','T257-role-publication-grouping',
 'T257-role-scoped-claim-receipt','T257-role-work-registration',
 'canonical-production-receipt','canonical-receipt-production',
 'canonical-work-or-operation-registration','canonical-addressed-derivation-block',
 'canonical-addressed-proof-memory','complete-native-route-field-projection',
 'retained-native-witness-or-index-not-replayed-proof'],
 'supported-source-role','addressed-publication-and-proof-memory',
 'Native Work/claim/receipt identity and exact source projection give publication, provenance or retained proof-memory roles. Historic Git-addressed sources and benchmark versions are preserved. The role is not a reproof of the underlying claim or a unary operation suggested by chronology.',
 ['Passed/reflects/executable source flags have no independent proof force.','Underlying proof authority and unresolved native inputs remain unchanged.']),
(['T257-role-literal-native-declaration','canonical-addressed-arrow-declaration',
 'canonical-carrier-description','canonical-guarded-production-declaration',
 'canonical-homotopy-difference-memory','canonical-possible-envelope-memory',
 'canonical-named-theorem-obligation','canonical-taylor-basis-address',
 'tail-exact-native-declaration'],
 'supported-source-role','guarded-native-declaration',
 'Exact native declarations retain carrier, endpoints, ordered coinputs, coefficients, domain, branch, variance, residual and source authority. Incidence or a matching sort name does not provide a map, coinput, invertibility or realization. Named theorem obligations remain obligations.',
 ['All runtime operands and native bindings remain uninstantiated.','Arity/display defects and missing coinputs are not repaired by the role interpretation.']),
(['canonical-exact-formal-statement-address','early-lean-source-role',
 'formal-statement-address-group-not-geometric-coherence'],
 'supported-source-role','formal-statement-address-only',
 'The exact retained formal statement and its source address, not its evocative name, determine the role. Arithmetic shadows and grouped statements do not prove the spectral, analytic or geometric narrative.',
 ['No historical Lean build replayed or new kernel-checked result inferred.','Geometric realization and coherence require their own inputs.']),
(['blind-public-port-proposal','natural-correspondence-capability-proposal',
 'empty-boundary-search-declaration-not-native-filler',
 'production-input-incidence-not-filled-operation',
 'prospective-question-incidence-not-solved-obligation'],
 'understood-open-role','unfilled-proposal-or-input-boundary',
 'The exact native prospective port, input incidence or empty-boundary request is understood. A formal/free filler is not a native filler; a proposed capability is not a map. The source-local operation may still require every named coinput and geometric guard.',
 ['No proposal is promoted or made composable.','Receiver-local filler, effectivity and compatibility remain explicit debts.']),
(['explicit-native-incidence-grouping','literal-addressed-incidence-registration',
 'main-noncanonical-higher-declaration'],
 'supported-source-role','addressed-incidence-grouping',
 'Actual native constructor site, bounded ordered operands and endpoint resolution establish the registered boundary/grouping role. Relative atlas rank is not point-set dimension. Source-local checks do not imply a universal reconstruction of the whole publisher.',
 ['No differential, commuting square or native higher filler inferred.','Nonlocal descriptors and source-specific guards remain.']),
(['native-EAG-archive-operand-projection','native-RW3-archive-operand-projection',
 'native-RWO-archive-operand-projection','native-RWT-archive-operand-projection',
 'native-SBG-archive-operand-projection'],
 'supported-source-role','strict-native-archive-projection',
 'The nonexecuting strict interpreter reconstructs the full emitted payload with unchanged factory ancestry and all finite loop operands; unsupported control invalidates the emitter. This establishes a retained archive address, not its mathematical theorem. Subword disjoint alphabets/opposite-block reversal, Koszul degrees, variable blocks and chart data remain source-specific.',
 ['No polynomial/geometric/analytic proof replayed.','Saved witnesses, alternate routes and computation status are historical, not independent evidence.']),
(['role-rejection'],'rejected-source-binding','contradicted-work-receipt-binding',
 'Two Work12854 records instead bind receipt Work13014/Claim182.230; the Work14106 edge instead binds receipt Work14134/Claim187.70. Exact identities contradict the advertised source binding. Preserve both sides; do not rescue the link by a weaker literal fallback.',
 ['Source-binding rejection only, not refutation of a mathematical theorem.','A corrected future link needs a distinct evidence-backed occurrence.'])]

def build():
    manifest=read_json(MANIFEST);probe=read_json(PROBE)
    names=[k for ks,*rest in GROUPS for k in ks]
    assert len(names)==len(set(names)) and set(names)==set(probe['by_kernel'])
    families=[{'kernel_ids':ks,'decision':d,'relation_role':role,'argument':arg,
      'retained_debt':debt} for ks,d,role,arg,debt in GROUPS]
    ep=read_json('theory263-bulk-exception-review.json')
    cp=read_json('theory263-coordinate-review.json')
    exceptions=ep['records']
    # These exact source scopes were read individually by main before this
    # serializer was executed. A failed checker remains withheld.
    explicit=[]
    for r in exceptions:
        decision='withheld' if r['advisory_decision']=='withheld' else 'supported-source-role'
        explicit.append({'record_ids':[r['record_id']],'decision':decision,
          'argument':r.get('argument',r.get('proposed_scope_not_admitted')),
          'relation_role':'individually-interpreted-native-source-role',
          'retained_debt':[r.get('reason','Underlying claim remains source-attributed, not re-proved.'),
            'All actual coinputs and realization guards remain; no executable binding.',r.get('retained_debt',[])]})
    coordinates=read_gzip('adjudication/theory263/coordinate-role-decisions-v1.jsonl.gz')
    assert len(coordinates)==47
    for r in coordinates:
        explicit.append({'record_ids':[r['record_id']],'decision':'supported-source-role',
          'argument':r['operative_claim'],'relation_role':'typed-historical-coordinate-interpretation',
          'retained_debt':r['retained_debt']+[r['advisory_refinements']]})
    residuals=read_gzip('adjudication/theory263/residual-rule-checks-v1.jsonl.gz')
    assert len(residuals)==497
    explicit.append({'record_ids':[r['record_id'] for r in residuals],
      'decision':'understood-open-role','relation_role':'conditional-native-residual-declaration',
      'argument':'Exact native residual declarations preserve their literal obstruction, loss, open obligation or forbidden-cast meaning. A field named kernel need not be a linear kernel; zero_means remains conditional source prose, not a proved iff. Literal true scope stops are governance, not mathematical counterexamples.',
      'retained_debt':['No residual is discharged by source interpretation.','No finite-stage or historical source limitation is silently generalized.']})
    for r in read_json('adjudication/theory263/residual-tail-v1.json')['records']:
        explicit.append({'record_ids':[r['record_id']],'decision':'understood-open-role',
          'relation_role':'individually-interpreted-residual-boundary','argument':r['operative_claim'],
          'retained_debt':r['retained_debt']})
    paths=[MANIFEST,RECORDS,PROBE,CHECKS,EXCEPTIONS,'adjudication/theory262/operational-records-v1.jsonl.gz',
      'theory263-bulk-preparation.md','theory263-bulk-exception-review.md','theory263-bulk-exception-review.json',
      'theory263-coordinate-review.md','theory263-coordinate-review.json','theory263-bulk-adjudication.md',
      'adjudication/theory263/coordinate-role-decisions-v1.jsonl.gz',
      'adjudication/theory263/residual-rule-summary-v1.json','adjudication/theory263/residual-rule-checks-v1.jsonl.gz',
      'adjudication/theory263/residual-tail-v1.json','apoly/theory263_main_bulk_decisions.py']
    cfg={'schema':'Theory263MainBulkAdjudication-v1','baseline_commit':BASELINE,
      'reviewer':'Theory263 main integrator','main_source_review_complete':True,
      'source_role_interpretation_only':True,'calibration_review_complete':True,
      'calibration_ids':manifest['calibration_ids'],'automatic_promotions':0,
      'mathematical_claims_verified':0,'generic_bindings_added':0,
      'input_pins':{p:file_sha(ROOT/p) for p in paths},
      'family_decisions':families,'explicit_decisions':explicit}
    install('theory263-bulk-adjudication.json',json_data(cfg))
    print({'families':len(families),'exact_kernel_ids':len(names),'explicit_groups':len(explicit)})

if __name__=='__main__':build()
