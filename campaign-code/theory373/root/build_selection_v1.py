"""Explicit root decisions; run only after the independent reviews are frozen."""
from pathlib import Path
import copy, json, hashlib
R=Path(__file__).resolve().parents[3]
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode(); f=R/p
    if f.exists(): assert f.read_bytes()==b,p
    else: f.parent.mkdir(parents=True,exist_ok=True); f.write_bytes(b)
    return pin(p)
review=read('campaign-code/theory373/root/reviewed-mathematics-freeze-v1.json')
assert review['root_adjudicated']
note=pin('campaign-code/theory373/root/mathematical-adjudication-v1.md')
sources=[('analytic','candidate-records-v1.json','records'),('geometry','candidates-v1.json',None),('integral-history','candidates-v1.json','records')]
records=[]
for lane,name,key in sources:
    d=read('campaign-code/theory373/'+lane+'/'+name)
    xs=d[key] if key else d['scoped']+d['pending']
    for original in xs:
        r=copy.deepcopy(original)
        r['record_kind']='pending-question' if 'pending' in r['record_kind'] else 'scoped-result'
        r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory373',integration_lane=lane,
                 automatic_promotions=0,semantic_executable=False,native_ports=0,receiver_scope_binding=False,
                 native_input_inferred=False,full_parent_closed=False,original_completion_tests_pending=True,
                 root_adjudication_required=False,status='pending' if r['record_kind']=='pending-question' else 'scoped-accepted',
                 origin='Explicit root mathematical selection with fresh independent reconstruction; no first-origin claim.',
                 authority_class='accepted-research-question' if r['record_kind']=='pending-question' else 'root-reviewed-written-and-independently-reconstructed-with-explicit-source-foundations')
        for p in r.get('evidence',[]): p['path']=pin(p['path'])['path']; assert pin(p['path'])['sha256']==p['sha256']
        r['evidence']+= [note]+review['reviews']
        r['original_advisory_guard_fields']=list(r['guards'])
        r['guards']=[g for g in r['guards'] if not g.startswith('Advisory only;') and not g.startswith('Advisoryonly;') and not g.startswith('Advisory result pending')]
        r['guards']+=['The specified scoped claims have root adjudication and fresh independent review; all mathematical qualifications in that adjudication are operative, and homology and dual cohomology variance remain distinct.']
        if lane=='geometry':
            r['evidence'] += [pin('campaign-code/theory373/geometry/supplement-seal-v1.json')]
            if 'Symn-Abel-Jacobi' in r['id']:
                r['guards'] += ['For translated Abel maps b_(m+n)=b_m+b_n-c0; retain the translated unit and polarization/rigidification.']
            if 'Hamiltonian-Floer' in r['id']:
                r['guards'] += ['Mixed HW(L0,L1) is a group/module; ring multiplication requires the chosen continuation identification with HW(L0,L0).']
        if 'marked-native-punctured-abelian-surface-retract' in r['id']:
            r['remaining_operand']='The actual C5 period recipe is now bound to the selected native target. Original affine Fermat84/95, source SNC, prescribed forcing/observer/state/core and polarization comparisons remain; the historical E2 carrier is a separate marked alternative.'
        records.append(r)
for original in read('campaign-code/theory373/review-analytic/new-advisory-candidates-v1.json')['records']:
    r=copy.deepcopy(original)
    r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory373',integration_lane='analytic',
             automatic_promotions=0,semantic_executable=False,native_ports=0,receiver_scope_binding=False,
             native_input_inferred=False,full_parent_closed=False,original_completion_tests_pending=True,
             root_adjudication_required=False,status='pending' if r['record_kind']=='pending-question' else 'scoped-accepted',
             origin='Actual literal-source review discovery with explicit root reconstruction; no first-origin claim.',
             authority_class='accepted-research-question' if r['record_kind']=='pending-question' else 'root-reviewed-written-with-computational-witness-and-explicit-source-foundations')
    for p in r['evidence']:assert pin(p['path'])['sha256']==p['sha256']
    r['evidence'] += [note]+review['reviews']
    records.append(r)
base=dict(schema='ReviewedTypedMathematics-v1',campaign='Theory373',integration_lane='integral-history',automatic_promotions=0,
          semantic_executable=False,native_ports=0,receiver_scope_binding=False,native_input_inferred=False,full_parent_closed=False,
          original_completion_tests_pending=True,root_adjudication_required=False,formal_verification_claimed=False,first_origin=False,origin='Root receiver-local derivation and fresh independent review; no first-origin claim.')
extras=[
 ('t373-native81-average-least3-no-integral-equivariant-split',
  ['retained-splitting-parallel-transfer','compiler-global-retained-choice','object-variety-law-adapter'],
  'On actual native H3 homology, the 81-translation average is a rank4 rational projector with least denominator3. Its integral invariant lattice maps to3Z4, so the quotient defect is (Z/3)^4 and there is no integral equivariant section.',
  'Construct native rational state/core and marked mixed-Hodge comparison with the actual [3] cover; retain arbitrary integral non-equivariant splittings as choices. Transport the homology projector to dual cohomology by transpose, not by copying the matrix.',
  ['Integral coefficients, all81 translations, actual84 marking and retained deck action.','Homology boundary-to-H3-to-compact sequence; cohomology is dual and reverses variance.','No contradiction to arbitrary non-equivariant integral splitting or rational MHS splitting.'],
  ['native-averaging-derivation-v1.md','native81-translation-projector-v1.json','native-averaging-freeze-v1.json']),
 ('t373-native-X3-global-Hspace-obstruction-and-Moore-loops',
  ['object-variety-law-adapter','group-tree-path-presentation','poly-affine-period-compactification'],
  'The original X3 admits no global continuous multiplication with two pointed homotopy units: such a multiplication forces trivial pi1 action on pi3, whereas the actual Laurent deck module has (t0-1)e0 nonzero. The canonical Moore-loop carrier has strict concatenation and retains the higher deck action.',
  'Construct a marked chain/state/metric/observer comparison to the changed Moore-loop carrier or an honest partial-law/correspondence receiver; compute further higher operations without collapsing the Laurent module to84 periods. Global multiplication on original X3 remains obstructed.',
  ['Original full marked three-skeleton; global continuity and two pointed homotopy units.','Actual integral pi1 action on pi3=Z[Z4]^81; no associativity assumption is required.','Moore loops are a changed carrier; no finite native/state/metric adapter supplied.'],
  ['native-hspace-obstruction-v1.md','hspace-deck-action-witness-v1.json','native-hspace-freeze-v1.json','foundation-address-qualification-v1.json'])]
parents={q['commitment_id'] for q in read('campaign-code/theory373/execution-scope-v1.json')['questions']}
for ident,ps,statement,remaining,guards,names in extras:
    assert set(ps)<=parents,(ident,ps)
    ev=[pin('campaign-code/theory373/root/primary-sources/'+n) for n in names]+[note]+review['reviews']
    for kind,suffix in [('scoped-result',''),('pending-question','-residual')]:
        r=dict(base,id=ident+suffix,parents=ps,statement=statement if not suffix else remaining,remaining_operand=remaining,guards=guards,evidence=ev,
               record_kind=kind,status='scoped-accepted' if not suffix else 'pending',authority_class='root-reviewed-written-and-independently-reconstructed' if not suffix else 'accepted-research-question')
        records.append(r)
rad=read('campaign-code/theory373/root/radial-state-heat-question-v1.json')
records.append(dict(base,id='t373-frontier-radial-native-state-core-clock-comparison',parents=rad['parents'],
                    statement=rad['question'],remaining_operand='Construct and independently check the complete radial Haar disintegration, B-coefficient normal state/reference/G81 maps, original324face versus81sheet comparison and full heat/Gamma domains, including logarithmic-domain and lumpability hostiles.',
                    guards=['Prospective formulas are not proved in Theory373.','Actual marked native radial retraction and punctured ambient Haar law.','H2 failure does not imply failure of logarithmic Gamma domains; dimension-specific Fourier guards remain.'],
                    evidence=[pin('campaign-code/theory373/root/radial-state-heat-question-v1.json'),pin('campaign-code/theory373/root/radial-state-heat-question-qualification-v1.json')],
                    record_kind='pending-question',status='pending',authority_class='accepted-research-question'))
records[-1]['prospective_test_menu']=[
    'Construct fullB tensor extension and actual state/reference adjoints; compare324face orientation labels with original81matrix sheets without identifying their algebras.',
    'Use an angular function supported in the interior of a single face to control radial sector seams. Prove its H1 behavior and actual H2 obstruction; test whether each fixed logarithmic Gamma power still has domain membership.',
    'Test whether the complete radial L2 image has only constants in the compact Laplacian domain. If so, use injective positive-time heat/Gamma smoothing to reject a global exact lumpability square. This is a proposed proof obligation, not a result in373.',
    'If exact lumpability fails, construct finite positive-time sandwich operators and determine their semigroup defect, state/core preservation and meaningful portable contract.'
]
for p in ['campaign-code/theory373/root/anytime-Gamma-Doeblin-question-v1.json','campaign-code/theory373/root/native-first-Postnikov-question-v1.json']:
    r=read(p)
    r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory373',status='pending',root_adjudication_required=False,
             receiver_scope_binding=False,native_input_inferred=False,original_completion_tests_pending=True,
             full_parent_closed=False,automatic_promotions=0,semantic_executable=False,native_ports=0,
             formal_verification_claimed=False,first_origin=False,
             origin='Explicitly accepted prospective successor question; formulas remain unproved.')
    r['evidence'] += [pin(p),note]
    records.append(r)
radial_pending=next(r for r in records if r['id']=='t373-frontier-radial-native-state-core-clock-comparison')
records.append(dict(base,id='t373-native-radial-Haar-face-scalar-conditional-operator',parents=radial_pending['parents'],
    statement='For Haar on the actual marked punctured four-torus, the complete native radial retract pushes to density1/12 relative to3-dimensional period-coordinate face Lebesgue measure. The two adjacent branches each have conditional weight1/2 and radial density4t^3; their integral gives a normal scalar UCP conditional operator, trace-adjoint to pullback, with EJ=Id and all81translation squares.',
    remaining_operand=radial_pending['remaining_operand'],
    guards=['Actual flat period-coordinate Haar law and complete324open native faces, lower-dimensional seams/deleted centers only discarded as null sets.','Density1/12 uses period-coordinate face area; a physical induced metric needs its own face Jacobian, not the same numerical density.','Scalar measurable conditional operator and finite matrix amplification; fullB-coefficient and original81/native state/core comparison remains pending.','Smooth nonconstant volume weights alter branch probabilities and radial density.','This scalar operator does not act on geometric homology; no period or heat/Gamma square follows.'],
    evidence=[pin('campaign-code/theory373/review-integral/corrective-investigations-v1.md'),note]+review['reviews'],
    record_kind='scoped-result',status='scoped-accepted',authority_class='root-reviewed-written-with-independent-Jacobian-reconstruction'))
assert len(records)==54 and len({r['id'] for r in records})==54
assert all(set(r['parents'])<=parents for r in records)
freeze('campaign-code/theory373/root/selected-records-input-v2.json',dict(explicit_root_whitelist=[r['id'] for r in records],records=records,automatic_promotions=0))
lifecycle=copy.deepcopy(read('campaign-code/theory372/root/local-debt-lifecycle-v1.json'))
lifecycle['current_campaign']='Theory373';lifecycle['new_exact_local_discharges']=0
freeze('campaign-code/theory373/root/local-debt-lifecycle-v1.json',lifecycle)
freeze('campaign-code/theory373/root/local-discharge-relations-v1.json',dict(rows=[],automatic_promotions=0))
pending=[r for r in records if r['record_kind']=='pending-question']; links=[]
for r in records:
    if r['record_kind']!='scoped-result':continue
    matches=[p for p in pending if p['id'].startswith(r['id']) or (r['id'].startswith('t373-analytic-') and p['id']=='t373-frontier-'+r['id'][len('t373-analytic-'):]+'-original-comparison')]
    if not matches:
        matches=[p for p in pending if p['remaining_operand']==r['remaining_operand'] and p['parents']==r['parents']]
    assert len(matches)==1,(r['id'],[m['id'] for m in matches])
    links.append(dict(scoped_record=r['id'],pending_record=matches[0]['id'],literal_remaining_operand=r['remaining_operand'],full_parent_closed=False))
freeze('campaign-code/theory373/root/residual-handoff-v1.json',dict(rows=links,standalone_pending=[r['id'] for r in pending if r['id'] not in {x['pending_record'] for x in links}],automatic_promotions=0))
coords=[]
for r in records:
    if r['record_kind']=='scoped-result':coords.append([r['id'],r['id'],{'actual_receiver':r['statement'],'open_comparison':r['remaining_operand']}])
freeze('campaign-code/theory373/root/coordinate-specs-v1.json',dict(coordinates=coords,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-SELECTION-FROZEN',records=len(records),scoped=26,pending=28)))
