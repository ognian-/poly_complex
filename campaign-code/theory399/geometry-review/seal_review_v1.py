from pathlib import Path
import hashlib,json,gzip,datetime

ROOT=Path('/home/ogi-agent/github/poly_complex');P=Path(__file__).parent;G=ROOT/'campaign-code/theory399/geometry'
def pin(path):
    b=path.read_bytes();return {'path':str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
cache={};bad=[];count=0
def walk(d,where):
    global count
    if isinstance(d,dict):
        if {'path','bytes','sha256'}<=d.keys():
            q=Path(d['path']);q=q if q.is_absolute() else ROOT/q;count+=1
            if str(q) not in cache:cache[str(q)]=pin(q) if q.exists() else None
            got=cache[str(q)]
            if got is None or (got['bytes'],got['sha256'])!=(d['bytes'],d['sha256']):bad.append({'where':where,'expected':d,'actual':got})
        for k,v in d.items():walk(v,where+'/'+str(k))
    elif isinstance(d,list):
        for k,v in enumerate(d):walk(v,where+'/'+str(k))
for f in ['advisory-packet-v1.json','seal-v1.json','manifest-v1.json','per-test-results-v1.json','source-actions-v1.json','effort-ledger-v1.json','binding-followups-v1.json.gz','facet-followups-v1.json.gz']:
    q=G/f;d=json.load(gzip.open(q)) if f.endswith('.gz') else json.loads(q.read_text());walk(d,f)
sources=json.loads((G/'source-read-and-pins-v1.json').read_text());sourcechecks=[]
for row in sources['pins']:
    q=ROOT/row['path'];b=q.read_bytes();lines=b.decode().splitlines()
    span='\n'.join(lines[row['start_line']-1:row['end_line']])
    full=hashlib.sha256(b).hexdigest()==row['sha256'];part=hashlib.sha256(span.encode()).hexdigest()==row['span_sha256']
    assert full and part
    sourcechecks.append({'path':row['path'],'full_digest_matches':full,'span_digest_matches':part,'window':[row['start_line'],row['end_line']],'read_only':True})
assert not bad,bad[:3]
audit={'schema':'Theory399GeometryReviewPinAudit-v1','nested_pin_occurrences':count,'distinct_paths':len(cache),'mismatches':bad,'source_windows':sourcechecks,'mirror_mutations':0,'automatic_promotions':0}
(P/'pin-audit-v1.json').write_text(json.dumps(audit,indent=2)+'\n')

notes={
15:('pass','All seven supported point classes restrict to zero in integral H4. Chow and higher-operation adapters remain.'),
17:('qualified','The new three-coordinate surface family has zero exceptional cup; arbitrary nondivisorial donors are unexcluded.'),
18:('qualified','Four specified CM19 donors only; exact character-count outputs reviewed without re-running counts; no family monodromy conclusion.'),
19:('pass','The Schubert cylinder has class15h2 by universal-family argument plus degree45, not degree alone.'),
20:('qualified','Product Hamiltonian and compatible split almost-complex setup; no full coupled Floer response or geometric normal frame.'),
21:('qualified','A1 model is a declared local formal extension; original fine compactification not identified.'),
22:('qualified','Weight and annihilator claims pass. Reject any reading as an integral MHS splitting: the order12 point-difference extension is nonzero integrally.'),
23:('pass','Reduced integral graph, degrees3/8, cohomological scalar12/projector and discriminant bound pass with inherited simple-rank4 and nonisogeny inputs.'),
24:('pass','GRR distinguishes full K classes; ch4 and v4 statements are integrated degrees, not full top Chow classes.'),
29:('qualified','Rank10 divisor matrix has geometric local-intersection justification. Nine rows primitive only in selected curve lattice; full NS saturation open.'),
31:('pass','Exact original Cech unit2 and residue sign comparison pass; F,V remain certified only to stated finite precision.'),
32:('pass','Prescribed T identity realized cohomologically, not full source p/Ext/HKR target or Chow idempotent.'),
33:('qualified','Actual joint family gives one Atiyah-obstruction-zero vector; j derivative concerns this varying donor family, not all possible fixed-donor lifts.'),
43:('qualified','Actual numerical40 recipes and Cech crystal are not the original rank10 physical state map or integral NS action.'),
47:('pass','Odd slopes cannot match half-integer Tate-twisted E slopes under finite extension; even classes remain eligible.'),
50:('pass','Full25 numerical rank5 reconstruction independently verified; arbitrary Chow/kernel question remains.'),
51:('qualified','Nonzero5-torsion retained under prime-to5 Lang push; field, norm0 and rational vanishing guards remain.'),
57:('pass','All25 numerical norm pairings match11C; no integral Chow norm equality inferred.'),
68:('qualified','Finite-field numerical/torsion advance supplies no characteristic-zero exceptional cup.'),
69:('pass','Full40 numerical rank8 and bounded public service pass independent matrix and changed/hostile tests; integral saturation/equations/Chow remain.')}
records=[]
for r in json.loads((G/'per-test-results-v1.json').read_text())['records']:
    ordinal=r['ordinal'];verdict,note=notes[ordinal]
    records.append({'ordinal':ordinal,'id':r['id'],'verdict':verdict,'review':note,'original_statement':r['statement'],
      'hypotheses_and_nonclaims_in_written_review':True,'remaining_operand':r['remaining_operand'],'missing_registered_producer_ids':r['missing_registered_producer']['registered_commitment_ids'],
      'original_literal_predicate_closed':False,'automatic_promotions':0})
rejections=[
 'A multiplier12 polarization similitude is an isometry.',
 'Cohomological idempotence proves Chow idempotence.',
 'The selected h-orthogonal integer kernel is saturated in full NS(S).',
 'The nonzero order12 or order15 puncture extension splits as an integral MHS.',
 'This joint-family j derivative rules out every fixed-donor deformation.',
 'Finite-precision original-marking F,V supplies an all-precision formal crystalline or physical-state comparison.',
 'Full rational numerical25/40 detection establishes Chow equality or integral NS saturation.',
 'Twelve plus five source actions means seventeen implemented source theorems.'
]
packet={'schema':'Theory399GeometryIndependentReview-v1','campaign':'Theory399','baseline':'84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd',
 'reviewed_input_seal':pin(G/'seal-v1.json'),'reviewed_packet':pin(G/'advisory-packet-v1.json'),
 'overall_verdict':'pass-with-explicit-qualifications','fatal_counterexample_to_scoped_main_results':False,
 'reviewed_test_count':len(records),'records':records,'rejected_overreadings':rejections,
 'independent_checks':pin(P/'independent-checks-v1.json'),'derivations_and_source_scope':pin(P/'review-v1.md'),'pin_audit':pin(P/'pin-audit-v1.json'),
 'new_candidate_deduction':{'statement':'The24 displayed curves span NS(S)_Q fixed by g^2; exactly8 anti-invariant rational divisor directions remain.','proof':'Invariant H2 has rank14 from inherited(8,6,4,4) g multiplicities; symplectic g fixes simple rank4T pointwise. Thus invariantNS rank10 equals new curve-span rank10.','authority':'written receiver-local deduction; root adjudication required','integral_saturation':False},
 'continuity_correction':'Inherited exact_required_input fields retain completed conjuncts at31,50,57,69. Use remaining_operand/next_exact_test to define successor blockers, preserving original question provenance.',
 'source_scope':{'literal_actions':12,'supplements':5,'local_TeX_windows_read':14,'web_primary_windows':['Tate1966 main theorem, pages1-2','Kerz-Saito1304.4400 TheoremIII and CorollaryIV, page3'],'native_constructor_count':0,'proposed_checked_instance_count':1,'source_actions_are_not_seventeen_implementations':True,'effort_ledger_is_estimated':True,'mirror_mutations':0},
 'Lean':{'new_proofs':0,'decision':'No scalar-only formal shadow. Dual-lattice annihilator is a possible stable future lemma; current proof and hostile lattices suffice for review.'},
 'old_probe_replays':0,'new_public_calls':12,'independent_detector_tensor_entries':1000,
 'write_scope':'campaign-code/theory399/geometry-review/','atlas_mutations':0,'commits':0,'pushes':0,'automatic_promotions':0,'root_sole_authority':True}
(P/'advisory-review-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
artifacts=[pin(q) for q in sorted(P.iterdir()) if q.is_file() and q.name!='seal-v1.json']
seal={'schema':'Theory399GeometryIndependentReviewSeal-v1','sealed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
      'review':pin(P/'advisory-review-v1.json'),'artifacts':artifacts,'automatic_promotions':0}
(P/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print('SEALED',len(records),'test verdicts;',count,'nested pins;',len(sourcechecks),'source spans;',len(artifacts),'review artifacts')
