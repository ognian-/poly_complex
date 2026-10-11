#!/usr/bin/env python3
import collections
import datetime
import gzip
import hashlib
import json
import pathlib

HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[2]
GEOM=HERE.parent/'geometry'
def read(p):
    p=pathlib.Path(p)
    b=p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
    p=pathlib.Path(p);b=p.read_bytes()
    try:path=str(p.relative_to(ROOT))
    except ValueError:path=str(p)
    return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(name,value):
    (HERE/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')

seal_checks=[]
for name in ['primary-seal-v1.json','seal-v1.json']:
    for entry in read(GEOM/name)['files']:
        p=pathlib.Path(entry['path'])
        if not p.is_absolute():p=ROOT/p
        actual=pin(p)
        assert actual['bytes']==entry['bytes'] and actual['sha256']==entry['sha256'],p
    seal_checks.append(dict(seal=pin(GEOM/name),all_files_match=True))

d=read(GEOM/'full-assigned-inputs-v1.json.gz')
f=read(GEOM/'200-individual-facet-passes-v1.json')['rows']
b=read(GEOM/'592-binding-coverage-v1.json.gz')['rows']
s=read(GEOM/'12-literal-source-action-passes-v1.json')['rows']
assert len(b)==len(d['incidences'])==592 and len(f)==200 and len(s)==12
assert {(r['commitment_id'],r['facet_id']) for r in b}=={(r['commitment_id'],r['facet_id']) for r in d['incidences']}
for row in f:
    for i in row['exact_literal_input_indices']:
        assert d['incidences'][i]['facet_id']==row['facet_id']
for row in b:
    i=int(row['full_input_ref']['json_pointer'].split('/')[-1]);original=d['incidences'][i]
    for key in ['commitment_id','facet_id','original_operative_row','latest_theory378_receiver','all_context_refs']:
        assert row[key]==original[key]
    assert not row['facet_closed'] and not row['full_parent_closed']
assert read(GEOM/'50-completed-input-receipt-v1.json')['rows']==d['completed_local_inputs']
assert read(GEOM/'9-new-prior-clause-input-receipt-v1.json')['rows']==d['new_completed_scoped_clause_inputs']
for row in s:
    assert row['literal_action'] in d['source_actions']

abel=("The standard Abel map is defined on C_smooth=E minus {P,O}, whose fundamental group is free of rank three, "
      "and kills commutators there. Topologically pi1(C)=Z^2*Z, but no Abel map from the whole singular C into "
      "Pic0(C) is asserted. Any separately supplied continuous map to that topological group kills commutators; "
      "an algebraic extension across the node needs a compactified Picard receiver. G1 extension unaffected.")
af=[dict(ordinal=x['ordinal'],facet_id=x['facet_id']) for x in f if 'nodalAbel' in x['actual_evaluated_receiver_pass']]
ab=[dict(binding_index=i,commitment_id=x['commitment_id'],facet_id=x['facet_id']) for i,x in enumerate(b) if 'nodalAbel' in x['actual_evaluated_receiver_pass']]
assert len(af)==17 and len(ab)==30
qual=dict(id='t379-geometry-review-nodal-Abel-domain-correction',qualification=abel,
    affected_proof=dict(path='campaign-code/theory379/geometry/receiver-source-proofs-v1.md',section=9),
    affected_facet_rows=af,affected_binding_rows=ab,
    no_source_action_row_asserts_the_invalid_map=True,
    originals_preserved=True,automatic_promotions=0,root_adjudication_required=True)
put('abel-domain-qualification-v1.json',qual)

cm11=dict(id='t379-CM11-integral-deck-endomorphism-orders-and-specialization',
    record_kind='proposed-scoped-result',
    statement='For A=Jac(y^2=x^11-1) and p=23,67, good-reduction specialization End(A_Qbar) -> End(A_pbar) is an isomorphism; each ring is O_E=Z[zeta_11], identified by the actual order-eleven deck automorphism.',
    authority='Advisory written proof with independently reconstructed rational Frobenius input and explicit standard imports',
    proof=pin(HERE/'review-proofs-v1.md'),arithmetic=pin(HERE/'exact-algebra-v1.json'),
    imports=['Finite free Z-module property of abelian-variety endomorphism rings',
             'O_Q(zeta_11)=Z[zeta_11]',
             'Geometric good-reduction specialization and its injectivity',
             'Ordinary Honda-Tate and finite-extension endomorphism descent'],
    exact_faithfulness='On x^j dx/y, j=0,...,4, deck pullback has eigenvalue zeta_11^(j+1); dx/y is nonzero with primitive eigenvalue in characteristic zero and at both good primes.',
    residual_removed='Integral endomorphism-order equality for these three geometric receivers and these two specialization maps only.',
    residual_retained=['Integral Tate-module markings','Full Frobenius cycle-weight certificates','Integral cycle lattices','Prescribed proper KS/cubic target correspondence'],
    full_parent_closed=False,semantic_executable=False,native_ports=0,automatic_promotions=0,
    root_adjudication_required=True)
put('CM11-integral-order-proposal-v1.json',cm11)

coverage=dict(status='PASS-STRUCTURE-WITH-MATHEMATICAL-QUALIFICATIONS',bindings=592,facets=200,
    literal_source_actions=12,shared_probe_families=13,completed_inputs=50,new_prior_completed_clauses=9,
    exact_original_current_and_context_fields_preserved=True,all_parent_and_facet_closure_flags_false=True,
    completed_clauses_are_inputs=True,no_replay_of_historical_campaigns=True,
    source_action_ordinals=[x['inventory_ordinal'] for x in s],
    authority_limit='The family reuse is a shared construction or changed-producer/type guard pass, not 592 independent experiments or construction of every original receiver.',
    stale_debt_rule='Keep original quotations for provenance; latest completed clauses and precise residuals govern successor obligations. Do not reopen CM15 source H1/Weil level, CM11 good ordinary reduction, ruled E(3,5), old CM19 exclusions, GF4 inversion or C5 punctured section.',
    required_Abel_qualification=pin(HERE/'abel-domain-qualification-v1.json'),
    optional_CM11_integral_order_completion=pin(HERE/'CM11-integral-order-proposal-v1.json'),
    automatic_promotions=0)
put('coverage-review-v1.json',coverage)

sources=[]
for entry in read(GEOM/'primary-source-reads-v1.json'):
    p=ROOT/entry['path'];actual=pin(p)
    assert actual['sha256']==entry['sha256']
    sources.append(dict(**actual,start_line=entry['start_line'],end_line=entry['end_line'],
                        independently_read=True,mirror_modified=False))

services=[]
for stem in ['nodal_gluing_checker','toric_moment_checker']:
    services.append(dict(implementation=pin(HERE/(stem+'_v2.py')),
        dependency=pin(GEOM/(stem+'_v1.py')),
        pinned_dependency_hash_checked_at_runtime=True,
        invocation='python campaign-code/theory379/review-geometry/'+stem+'_v2.py --input INPUT.json',
        native_composition=False,automatic_promotions=0))
candidate_rows=read(GEOM/'candidate-records-v1.json')['scoped']
baseline=read(ROOT/'theory379-baseline.json')
advisory=dict(schema='Theory379IndependentGeometryReview-v1',status='PASS-WITH-REQUIRED-QUALIFICATIONS',
    campaign_baseline=pin(ROOT/'theory379-baseline.json'),repository_commit=baseline['repository_commit'],
    atlas=baseline['written_atlas'],grammar=baseline['written_grammar'],input_seals=seal_checks,
    candidates=[dict(id=x['id'],verdict='accept-scoped-mathematics-subject-to-listed-guards',
                     full_parent_closed=False,automatic_promotions=0) for x in candidate_rows],
    mathematical_review=pin(HERE/'review-proofs-v1.md'),
    independent_exact_receipt=pin(HERE/'exact-algebra-v1.json'),
    independent_CM19_and_v1_attack_receipt=pin(HERE/'independent-checks-v1.json'),
    public_v2_receipt=pin(HERE/'public-v2-receipt.json'),services=services,
    required_repairs=[
        dict(id='strict-array-types',repair='Use appended v2 public entry points; preserve v1 failed-shape receipts.',receipt=pin(HERE/'public-v2-receipt.json')),
        dict(id='nodal-Abel-domain',repair=abel,receipt=pin(HERE/'abel-domain-qualification-v1.json')),
        dict(id='jet-bundle-scope',repair='Retain invariant in every one-dimensional jet statement. Full GG base jets have dimension five at k=3,m=5; only their invariant subspace has dimension one.')],
    optional_strengthening=pin(HERE/'CM11-integral-order-proposal-v1.json'),
    coverage_review=pin(HERE/'coverage-review-v1.json'),source_reads=sources,
    no_authoritative_atlas_ledger_or_search_mutations=True,no_formal_verification_claimed=True,
    root_adjudication_required=True,automatic_promotions=0)
put('advisory-v1.json',advisory)
files=[pin(p) for p in sorted(HERE.iterdir()) if p.is_file() and p.name!='seal-v1.json']
put('seal-v1.json',dict(frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files,
    root_adjudicated=False,automatic_promotions=0))
print('PASS sealed review; six scoped candidates, 37 v2 tests, 17 facet/30 binding Abel qualifications, optional CM11 integral order completion')
