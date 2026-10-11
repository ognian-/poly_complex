"""Fresh direct joins of all current analytic receiver guards; advisory only."""
from pathlib import Path
import json, gzip, hashlib
from datetime import datetime, timezone

BASE=Path('campaign-code/theory375/analytic')
HERE=Path(__file__).resolve().parent
def read(path):
    b=Path(path).read_bytes()
    return json.loads(gzip.decompress(b) if str(path).endswith('.gz') else b)
def canon(o):
    return json.dumps(o,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def sha(o): return hashlib.sha256(canon(o)).hexdigest()
def pin(path):
    b=Path(path).read_bytes()
    return {'path':str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def verify(p):
    actual=pin(p['path'])
    assert actual['sha256']==p['sha256'] and actual['bytes']==p['bytes'],p['path']
def resolve(o,ptr):
    for token in ptr.strip('/').split('/'):
        token=token.replace('~1','/').replace('~0','~')
        o=o[int(token)] if isinstance(o,list) else o[token]
    return o

seal=read(BASE/'seal-v1.json')
for p in seal['artifact_pins']: verify(p)
verify(seal['advisory'])
inventory=read(BASE/'inventory-read-v1.json')
receivers=read(BASE/'receiver-passes-current-freeze-v1.json.gz')['receivers']
facets=read(BASE/'facet-role-passes-v1.json')['facets']
parents=read(BASE/'parent-passes-current-freeze-v1.json')['parents']
source=read(BASE/'source-passes-current-freeze-v1.json')['source_passes']
scope=read('campaign-code/theory375/execution-scope-v1.json')
role_by_facet={f['facet_id']:f for f in facets}
parent_by_id={p['commitment_id']:p for p in parents}
assert len(receivers)==len(inventory['incidences'])==853
assert len(facets)==228 and len(parents)==17 and len(source)==12
role_guard_review={
 'analytic_sector':'L2 spectral bound does not assert weak-star uniform sector bounds or native RDIC core.',
 'contact':'All signed central multiplicities, fixedmetric heat expansion and moving-label/fixed-Hilbert distinction retained; P3/P4 conditional convention only.',
 'cusp':'Positive changed continuous-corner law retains infinite mean/cusp but no original law identity, physical density, Mellin/TV or native arctan port.',
 'dirac':'Common actual Dirac seminorm and Toeplitz image E_N only; B constants in Lipkernel; UCP pair not multiplicative.',
 'entropy':'Declared scalar ancillary marginal versus fixed-B/original81 reference; extended relative entropy and access guards retained.',
 'face_form':'Intrinsic matched-seam form differs from ambient compression; H1 does not make radial range a semigroup invariant subspace.',
 'face_regularization':'Selected positive three-face orbit, exact equal averages and matched H1, sigmaL2 for form norm; no allinput unit-preserving synthesis.',
 'free_reset':'Marked word law, PD beta delta_e subtraction and normal multiplier distinct from reduced coefficient-state existence; BASE sharpness supplied, WHOLE optimum pending.',
 'history':'Ordered marks, initialized whole histories and actual inverse fibre need independent maps; entropy/reset does not retain words.',
 'jet':'Actual ordinary characteristic0 nonlinear jets distinct from top quotient; new real cusp operation not an analytic germ through0.',
 'jump_entropy':'Whole nonlocal logarithmic energy is actual identity, strictly above sqrt-energy for nonconstant bounded state; unbounded/entangled convergence pending.',
 'metric':'Full tensor, branch/measure and force retained; n2 energy, n3 degree and n4 Jacobian cannot identify native metric/observer maps.',
 'power':'Flat normalized power and integer cellular/semilinear producers have separate variance; root must consume later supplied native/fine-period comparisons.',
 'selection':'Actual common prior, event normalizer and retained fibres required; equal dimension/entropy cannot supply a measure/transition.',
 'stein':'Positive damping and operator-first independent legs retain infinite mean; finitefeature PSD not characteristic, selected-law correction pending.',
 'weighted_transport':'Weighted div(mu*v), full tensor, prescribed force and all boundary work retained; skew correction alone fails unit.'}

binding_reviews=[]
context_count=0
for i,(old,new) in enumerate(zip(inventory['incidences'],receivers)):
    assert new['binding']=={'commitment_id':old['commitment_id'],'facet_id':old['facet_id'],'lane_ordinal':i}
    assert new['literal_original_operative_row']==old['original_operative_row']
    assert new['literal_original_guard_projection']==old['original_operative_row'].get('guards')
    assert new['literal_original_remaining_operand']==old['original_operative_row'].get('remaining_operand')
    assert new['all_context_refs']==old['all_context_refs']
    assert new['original_operative_reconstruction_chain']==old['original_operative_reconstruction_chain']
    assert new['literal_parent_completion_test']==parent_by_id[old['commitment_id']]['completion_test']
    assert new['literal_parent_question']==parent_by_id[old['commitment_id']]['question']
    assert new['broader_parent_closed'] is False and new['automatic_promotions']==0 and new['native_ports']==0
    assert new['NEW_own_proposal'] and new['NEW_own_test'] and new['NEW_own_falsifier'] and new['NEW_own_source_pertinence']
    for ref in old['all_context_refs']:
        value=resolve(scope,ref['json_pointer'])
        assert sha(value)==ref['canonical_sha256']
        assert len(canon(value))==ref['canonical_bytes']
        context_count+=1
    role=role_by_facet[old['facet_id']]['role']
    binding_reviews.append({'lane_ordinal':i,'commitment_id':old['commitment_id'],'facet_id':old['facet_id'],
      'literal_guards_remaining_operand_and_context_hashes_match':True,
      'original_question_and_completion_test_match':True,
      'original_context_occurrences':len(old['all_context_refs']),
      'local_review':role_guard_review[role],
      'disposition':'ACCEPT guarded prospective application; NOT proof of original parent or native realization.'})
assert context_count==1807
for p in parents:
    actual=resolve(scope,p['full_question_ref']['json_pointer'])
    assert sha(actual)==p['full_question_ref']['canonical_sha256']
    assert len(canon(actual))==p['full_question_ref']['canonical_bytes']
for f in facets:
    assert f['new_probe'] and f['missing_or_falsifier'] and f['own_receiver_guards']
    assert f['full_parent_closed'] is False
    assert f['all_binding_ordinals']==[i for i,r in enumerate(receivers) if r['binding']['facet_id']==f['facet_id']]

spans=read(BASE/'primary-source-spans-v1.json')
primary_checks=[]
for span in spans:
    a=span['primary_anchor']; raw=Path(a['path']).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==a['sha256']
    assert a['end_line']<=len(raw.decode().splitlines())
    primary_checks.append({'global_action':span['global_ordinal'],'path':a['path'],
      'start_line':a['start_line'],'end_line':a['end_line'],
      'actual_primary_file_pin_verified':True,
      'fresh_reviewer_read_extent':'Selected clauses; all designated full proofs and imports remain explicitly unread debt.'})
assert sorted(s['global_source_inventory_index'] for s in source)==[3,4,5,6,7,14,28,29,38,39,40,45]
for s in source:
    assert s['source_theorem_imported'] is False and s['primary_full_proof_dependencies_independently_verified'] is False

feedback=read(BASE/'afterfeedback-search-v2.json.gz')
for p in feedback['feedback_inputs']:verify(p)
verify(feedback['root_current_metadata_receipt'])
assert feedback['counts']['total_queries']==len(feedback['queries'])==1026
assert feedback['automatic_promotions']==0 and feedback['native_ports']==0
assert feedback['primary_unread_occurrences_are_pending_debt'] is True

record={
 'schema':'Theory375FreshAnalyticReceiverGuardReview-v1',
 'utc':datetime.now(timezone.utc).isoformat(),'status':'PASS with explicit later-producer qualifications',
 'checked_author_seal_pins':len(seal['artifact_pins']),
 'assigned_facets':len(facets),'receiver_bindings':len(receivers),'all_context_occurrences':context_count,
 'parents':len(parents),'literal_source_actions':len(source),'primary_file_span_pins':len(primary_checks),
 'binding_reviews':binding_reviews,'primary_file_checks':primary_checks,
 'current_feedback_input_pins_verified':True,'final_current_queries':1026,
 'historical_first889_queries':'Preserved qualified stale-pin historical exposure; not used as current final proof pins.',
 'all_broader_parent_closures':0,'automatic_promotions':0,'native_ports':0,
 'math_authority':'Guard/current-context conservation is separate from independent written mathematical reconstruction. No source theorem or native admission follows from these joins.'}
(HERE/'receiver-guard-review-v1.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:record[k] for k in ('status','checked_author_seal_pins','assigned_facets','receiver_bindings','all_context_occurrences','parents','literal_source_actions','final_current_queries')},indent=2))
