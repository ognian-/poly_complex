"""Root append-only current pointers; no mathematical collection mutation."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
from atlas_delta_adapter import digest_value
from theory154_atlas import fast_materialize

R = Path(__file__).resolve().parents[2]
def read(p): return json.loads((R / p).read_text())
def pin(p): return dict(path=p, sha256=sha256((R / p).read_bytes()).hexdigest())
def write(p, value):
    q = R / p
    q.parent.mkdir(parents=True, exist_ok=True)
    assert not q.exists(), p
    q.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

conventions = deepcopy(read('theory360-coordinate-conventions.json'))
conventions.update(schema='Theory361CoordinateConventionReceipt-v1',
    previous=pin('theory360-coordinate-conventions.json'),
    compact_cylinder=dict(coordinate_id='coord-t361-cone-pairing',
        variance='H1(E,Z)(-1) to H3(compact Fermat cubic,Z), via codimension2 incidence; cohomological Gysin conventions',
        gram=[[0,-2],[2,0]], orientation='complex divisor orientation and integral symplectic elliptic basis',
        saturation_index_candidates=[1,2], individual_three_saturation=True,
        all_cone_sum_three_saturation_claimed=False, native_GL10_marking_supplied=False),
    compact_domination=dict(degree=9, target='actual compact Fermat cubic',
        chosen_CM_marking_field='Q(zeta3)', alternative_eta_minus_one_map_field='Q',
        integral_inverse_claimed=False, source_resolution='three ordered smooth curve blowups'),
    retained_complements=dict(ordinary_integral_parameter_count=2540,
        equivariant_base_ring='Z[1/3]', equivariant_integral_complement_exists=False,
        ordinary_integral_complements_exist=True, geometric_MHS_section_claimed=False),
    original_clock_cell=dict(event='S1 in [-log(19/20),-log(1/20)]',
        probability_lower='64996560523/500000000000',
        probability_upper='479142532573/500000000000',
        quadrature_error='1/512', moments=64, law_atoms_created=False),
    work2_orientation=dict(coefficients='integral J0 with real bounded parameters',
        full_constraints=85, mixed_common_sink_required=True,
        general_sink_mismatch_formula_proved=False),
    proof=pin('theory361-main-integration.md'), compact_proof=pin('theory361-compact-adjudication.md'))
write('theory361-coordinate-conventions.json', conventions)

parent='atlas-deltas/theory361-compact/atlas/manifest.json'
m=read(parent); old=fast_materialize(parent)
cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
overlay=deepcopy(m['top_level_overlay'])
keys=('current_canonical_trajectories','current_literal_goal_revision',
      'current_portable_contracts','current_receiver_scope_clarifications',
      'current_root_adjudication','current_original_question_context',
      'current_coordinate_conventions')
oldrefs={k:overlay.get(k) for k in keys}
coords=read('theory361-compact-coordinate-delta.json')
assert coords['target_count']==1455
updates=dict(identifier='Coh_poly/Theory361-current-context/v1', parent=parent,
    active_search=dict(backend='theory361_live_search_current', entrypoint='apoly/theory361_search.py'),
    current_canonical_trajectories=pin('theory361-mathematical-trajectories.json'),
    canonical_trajectory_scope='root mathematical probes; actual operational evaluation is a separate append-only policy receipt',
    current_literal_goal_revision=pin('adjudication/theory361/manifest.json'),
    current_portable_contracts=pin('theory361-mechanism-contracts.json'),
    current_root_adjudication=pin('theory361-commitment-adjudication-v3.json'),
    current_original_question_context=pin('theory361-question-context-v3.json'),
    current_source_context=pin('theory361-source-context-manifest-v3.json'),
    current_source_excerpt_provenance_refinement=pin('theory361-source-excerpt-pin-refinement.json'),
    current_candidate_evidence_refinement=pin('theory361-candidate-evidence-refinement.json'),
    current_coordinate_conventions=pin('theory361-coordinate-conventions.json'),
    coordinate_registry=dict(metadata='theory361-compact-coordinate-delta.json',
        delta=coords['jsonl'], count=coords['target_count']),
    grammar='atlas-deltas/theory361-compact/grammar-manifest.json', work=41735,
    current_compact_geometry=pin('theory361-compact-adjudication.md'),
    current_compact_guard_refinement=pin('theory361-compact-guard-refinement.json'),
    source_authority='root-reviewed selected exact spans and guarded receiver-local source controls; full parents remain pending',
    historical_V2_selected_span_pair_is_invalid=True,
    inherited359_receiver_scope_clarification_intentionally_retained=True,
    inherited360_admission_evidence_refinement_intentionally_retained=True)
overlay.update(updates)
target={**overlay, **{c:old[c] for c in cols}}
ds={}; cs={}
for col in cols:
    p='atlas-deltas/theory361-current/atlas/'+col+'.jsonl'
    q=R/p; q.parent.mkdir(parents=True,exist_ok=True); assert not q.exists(); q.write_bytes(b'')
    ds[col]=dict(path=p,file_sha256=sha256(b'').hexdigest(),record_count=0)
    cs[col]=dict(parent_length=len(old[col]),delta_length=0,
        target_length=len(old[col]),target_collection_digest=digest_value(old[col]))
p='atlas-deltas/theory361-current/atlas/manifest.json'
write(p,dict(format_version=2,parent_manifest=parent,parent_manifest_sha256=pin(parent)['sha256'],
    parent_semantic_digest=digest_value(old),top_level_overlay=overlay,deltas=ds,collections=cs,
    target_semantic_digest=digest_value(target)))
write('theory361-current-context-publication.json',dict(schema='Theory361CurrentPointerMetadataPublication-v1',
    parent=pin(parent),current=pin(p),inherited_current_fields=oldrefs,root_current_fields=updates,
    mathematical_rows_added=0,mathematical_rows_rewritten=0,global_counts=overlay['global_counts'],
    grammar_total=45782,coordinate_total=1455,automatic_promotions=0))
assert digest_value(fast_materialize(p))==digest_value(target)
print('PASS zero-row current pointer overlay; compact mathematics and all collection digests preserved')
