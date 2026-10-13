"""Final advisory source binding and bounded independent discovery-text review."""
from pathlib import Path
import hashlib,json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
def pin(p):
 raw=(ROOT/p).read_bytes();return dict(path=p,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def save(name,data):
 raw=(json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();p=OUT/name
 assert not p.exists() or p.read_bytes()==raw
 p.write_bytes(raw);return pin(str(p.relative_to(ROOT)))

oldpath='campaign-code/theory399/continuity-review/source-audit/source-review-v3.json'
selectedpath='campaign-code/theory399/root/selected-records-input-v4.json'
data=json.loads((ROOT/oldpath).read_text());sel=json.loads((ROOT/selectedpath).read_text())
assert pin(selectedpath)['sha256']=='e84e28a9284644445c662cfcd7cf5635eb6cf49cf7871b1134cd7d6a2fb5b0ef'
T={r['ordinal']:(i,r) for i,r in enumerate(sel['records'])}
for r in data['rows']:
 i,current=T[r['consumer_test_ordinal']]
 r['previous_current_selected_ref']=r['current_primary_result_ref']
 r['current_primary_result_ref']=dict(manifest=pin(selectedpath),json_pointer=f'/records/{i}',full_record_preserved=True)
 r['current_selected_statement']=current['statement'];r['actual_receiver']=current['actual_receiver']
 r['current_receiver_guards']=current['guards'];r['actual_missing_input']=current['remaining_operand']
 r['current_selected_next_exact_test']=current['next_exact_test']
 r['evidence']=[pin(selectedpath) if '/root/selected-records-input-v' in p['path'] else p for p in r['evidence']]
 r['evidence'].append(pin('campaign-code/theory399/root/mathematical-adjudication-v4.md'))
data.update(schema='Theory399RootSourcesCurrentSelectionReview-v4',root_selected_input=pin(selectedpath),
 predecessor_source_review=pin(oldpath),final_source_audit_advisory=True,
 v4_rebinding='Same49 exact source-consumer comparisons, each now bound to the final operative selectedv4 receiver, guards, current result, remaining operand and successor. All source-specific questions/producers/falsifiers remain explicit.',
 proposed_root_supplement_rows=[dict(id=sid,consumer_test_ordinals=[r['consumer_test_ordinal'] for r in data['rows'] if r['source_kind']=='supplemental' and r['source_id']==sid],
       source_consumer_comparisons=[r for r in data['rows'] if r['source_kind']=='supplemental' and r['source_id']==sid],
       source_implementation_credit=0,native_composition=False,source_closed=False,automatic_promotions=0)
       for sid in data['root_supplemental_source_ids']])
data['input_pins']+=[pin(selectedpath),pin(oldpath),pin('campaign-code/theory399/root/mathematical-adjudication-v4.md')]
assert len(data['rows'])==49
assert len({(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal']) for r in data['rows']})==49
for r in data['rows']:
 assert r['source_specific_question'] and r['actual_missing_producer'] and r['falsifier'] and r['receiver_specific_next_exact_probe']
 assert r['current_primary_result_ref']['manifest']==pin(selectedpath)
 assert r['independent_execution_credit']==0 and r['new_source_implementation_credit']==0
source_final=save('source-review-v4.json',data)

draftpath='campaign-code/theory399/continuity-review/draft-root/cantor-discovery-consumer-results-v2.json'
draft=json.loads((ROOT/draftpath).read_text())
groups={}
for i,r in enumerate(draft['rows']):
 groups.setdefault(r['producer_specific_comparison'],[]).append(dict(discovery_id=r['discovery_id'],consumer_test_ordinal=r['consumer_test_ordinal'],json_pointer=f'/rows/{i}'))
assert len(groups)==77 and len(draft['rows'])==131

fixes=[
 dict(id='unsupplied-metric-projection-on-sphere-comparison',severity='substantive-authority-overread',
      pairs=[['t397-analytic-zero-initial-relative-floor',60],['t398-analytic-nonfilling-reducing-corner-entropy',60]],
      field='producer_specific_comparison',
      issue='The assertion that the local sphere contraction is generally nonreducing for the metric generator presumes an original common metric/operator projection that is not supplied.',
      replacement='The local sphere contraction has no supplied realization as a reducing projection for the original metric generator. A zero-initial reducing-corner entropy result can transfer only after constructing that common state/operator map and checking commutation and conditional expectation on its domain. Otherwise retain observable hidden initialization and do not infer autonomous projected entropy dynamics.',
      falsifier='Require a declared E on the actual original generator domain and verify [E,L]=0. A chain contraction alone does not define such an E.'),
 dict(id='signed-skew-checker-not-fox-checker-without-coefficient-map',severity='substantive-authority-overread',
      pairs=[['t398-signed160-relations-faithful220-truncation',73]],
      field='producer_specific_comparison',
      issue='The degree10 signed-skew regular representation and the unaugmented original Fox group-ring presentation are distinct coefficient receivers. No supplied map permits calling the first a checker of signs in the second.',
      replacement='The degree-at-most10 faithful regular truncation has dimension286, kernel159,216 relations and264 next relations on its signed LEFT skew-algebra receiver. To compare those identities with the original Fox presentation, first construct an explicit coefficient/algebra and chain map preserving the original words, degree-four torsion and sign variance. The finite truncation supplies neither that map, all-degree faithfulness nor geometric fillers for the31 relation disks.',
      falsifier='Test the proposed coefficient map on two noncommuting original generators and their signed product before transferring any finite skew-algebra identity to a Fox row.'),
 dict(id='static-circulation-not-established-dynamic-mass-mode',severity='substantive-receiver-conflation',
      pairs=[['t398-retained-projection-memory-crossline',61]],
      field='producer_specific_comparison',
      issue='The240 hidden circulation directions are static edge-current energy data. The scalar cable DtN mass is derived from length-measure propagation; no argument identifies those240 circulation directions as its dynamic modes.',
      replacement='Finite projection memory records eliminated vertex modes. The cable scalar DtN response has edge-length-dependent mass and higher frequency terms, while its240 invisible circulation directions belong to the separate static current-energy comparison. Equality of static Schur energy does not identify these dynamic memory kernels. Compare their initialized transfer maps and frequency expansions under all85 linear observables and the flux-shifted periods before proposing a common dynamic realization.',
      falsifier='Require an explicit map from the240-dimensional current-circulation space into the scalar dynamic receiver before attributing its mass or modes to those directions.'),
 dict(id='rational-mhs-splitting-versus-integral-choice',severity='precision-required',
      pairs=[['rees-haar-extension-full-nearby-cycles',56]],
      field='producer_specific_comparison',
      issue='The torsion extensions do split after the appropriate primes are inverted, hence rationally. A rational state-elimination identity supplies no integral MHS splitting or original period/state map.',
      replacement='The nine-memory realization retains real hidden initialization and coarse mass but has no supplied integral weight filtration. The order12/15 mixed-Hodge extensions split after inverting their respective primes, while rational linear state elimination does not construct an integral MHS splitting or its original period/coefficient comparison. Supply that marked map before treating hidden states as nearby-cycle summands.',
      falsifier='Reject either denying the known rational splitting or inferring an integral marked MHS splitting from it.'),
 dict(id='retain-both-primary-prime-sets',severity='precision-required',
      pairs=[['rees-haar-extension-full-nearby-cycles',60]],
      field='producer_specific_comparison',
      issue='For the256-puncture order12 extension the relevant integral primes are2 and3. The3/5 data belongs to the distinct2025-puncture order15 receiver.',
      replacement='The175 local linking spheres support integral AW corrections, while the256-puncture H3 has weight3 rank4, weight4 rank255 and a nonzero order12 integral extension. A local sphere decomposition does not choose its integral MHS splitting: glue through the actual localization boundary retaining2/3-primary data. When comparing the separate2025-puncture degree25-isogeny receiver, retain its order15 extension and3/5-primary data separately.',
      falsifier='Reject dropping the2-primary part of the order12 extension or interchanging the two puncture receivers.'),
 dict(id='six-label-outside-declared-memory-service-domain',severity='operational-guard-precision',
      pairs=[['actual-interleaved-AF-checker-and-original-core',56],['ordered-AF-shifted-geometric-Mellin-service',56]],
      field='producer_specific_comparison',
      issue='The nine-memory six-label construction is outside the separately admitted service raw-hidden-dimension6 budget. A required common operator comparison should not imply present service acceptance.',
      replacement='A certified AF/Mellin scalar can be an input only after an actual coefficient/state/operator comparison with the81-vertex observer and its coarse Gram. The six-label observer has nine minimal hidden states and extra wrap couplings, and it lies outside the current memory service raw-hidden-dimension6 budget. Its explicit written/exact realization remains valid; accepting it through that service would require a separately reviewed contract extension. Matching scalar output supplies neither comparison.',
      falsifier='Reject a claim that the current public memory service accepts the six-label observer or that service rejection disproves its explicit nine-memory construction.'),
]

pair_lookup={(r['discovery_id'],r['consumer_test_ordinal']):r for r in draft['rows']}
for fix in fixes:
 for pair in fix['pairs']:assert tuple(pair) in pair_lookup
review=dict(schema='Theory399IndependentRootDiscoveryComparisonReview-v1',
 authority='Fresh bounded independent semantic review of77 authored texts over131 inherited discovery-consumer pairs. No original theorem replay or automatic promotion.',
 reviewed_input=pin(draftpath),distinct_texts_reviewed=77,exact_pairs_reviewed=131,
 critical_mathematical_counterexample_found=False,
 substantive_corrections_required=3,precision_corrections_required=3,
 findings=fixes,
 verdict='Advisory approval after the three substantive wording corrections and the specified precision guards; no broader mathematical closure.',
 unchanged_comparison_scope='The remaining71 distinct texts are consistent with selectedv3/v4 and reviewed root/addendum evidence under their stated source, field, domain, state and native-realization guards. This is semantic consistency, not new execution or blanket theorem verification.',
 current_selected=pin(selectedpath),source_final=source_final,
 evidence=[pin('campaign-code/theory399/root/mathematical-adjudication-v4.md'),
           pin('campaign-code/theory399/root/memory-and-cable-derivations-v1.md'),
           pin('campaign-code/theory399/surprise-integral-review/root-addendum/derivations-v1.md'),
           pin('campaign-code/theory399/af-source/constructions-and-bounds-v1.md'),
           pin('campaign-code/theory399/integral-history/derivations-v1.md')],
 independent_execution_credit=0,new_source_implementation_credit=0,automatic_promotions=0)
review_final=save('discovery-comparison-review-v1.json',review)
seal=save('final-source-audit-seal-v4.json',dict(schema='Theory399FinalSourceAuditSeal-v4',
 artifacts=[source_final,review_final],operative_selected=pin(selectedpath),
 validation=dict(source_consumer_pairs_unique=49,root_consumers=43,nonroot_coconsumers=6,root_supplements=11,
                 each_source_question_missing_producer_falsifier_present=True,each_current_ref_binds_selected_v4=True,
                 reviewed_discovery_pairs=131,distinct_discovery_comparisons=77),
 old_sealed_v1_unchanged=True,authority='Advisory final audit seal only; root remains sole adoption authority.',
 automatic_promotions=0,implementation_credit=0))
print(json.dumps(dict(source=source_final,discovery_review=review_final,seal=seal),sort_keys=True))
