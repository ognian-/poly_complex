"""Root publication of manually reviewed scoped mathematics; never closes a parent."""
from pathlib import Path
from hashlib import sha256
import copy
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
from federated_atlas import manifest_chain, canonical as atlas_canonical


def data(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2,
                       allow_nan=False) + '\n').encode()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':'), allow_nan=False).encode()


def read(path):
    return json.loads((ROOT / path).read_bytes())


def pin(path):
    path = Path(path)
    if path.is_absolute():
        path = path.relative_to(ROOT)
    raw = (ROOT / path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(path, value, *, raw=False):
    path = ROOT / path
    content = value if raw else data(value)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != content:
        raise ValueError('Frozen output differs: ' + str(path))
    path.write_bytes(content)
    return pin(path)


NOTE = 'campaign-code/theory369/root/mathematical-adjudication-v1.md'
A = 'campaign-code/theory369/analytic/'
G = 'campaign-code/theory369/geometry/'
I = 'campaign-code/theory369/integral-history/'
RA = 'campaign-code/theory369/review/analytic/'
RG = 'campaign-code/theory369/review/geometry/'
RI = 'campaign-code/theory369/review/integral/'
RECORDS = 'atlas-deltas/theory369/reviewed-records-v1.json'
ADMISSION = 'campaign-code/theory369/root/scoped-math-admission-v1.json'
records = []


def admit(ident, claim, parents, guards, remaining, evidence, *, kind='scoped-result',
          authority='independently-reconstructed-written', origin=None, qualification=None):
    assert ident not in {r['id'] for r in records}
    records.append(dict(schema='ReviewedTypedMathematics-v1', id=ident, campaign='Theory369',
        record_kind=kind, statement=claim, parents=sorted(set(parents)), guards=guards,
        remaining_operand=remaining, original_completion_tests_pending=True,
        authority_class=authority, root_qualification=qualification,
        origin=origin, evidence=[pin(p) for p in dict.fromkeys([NOTE, *evidence])],
        semantic_executable=False, native_ports=0, full_parent_closed=False,
        automatic_promotions=0, formal_verification_claimed=False,
        receiver_scope_binding=False, native_input_inferred=False,
        status='pending-question' if kind == 'pending-question' else 'scoped-result-with-guards'))


analytic = read(A + 'typed-candidates-v2.json')['candidates']
for c in analytic:
    ident = c['candidate_id']; guards = list(c['guards']); claim = c['hypothesis_or_scoped_result']
    qualification = None
    if ident == 't369-contact-gap-cusp-and-heat-collapse-scale':
        qualification = 'Interior cusp on h>=1 requires A_ell>pi^2+2pi; equality gives only the endpoint h=1.'
        guards.append(qualification)
        claim = claim.replace('Actual contact gap has a derivative jump2pi² at its branch crossing;',
                              'When A_ell>pi²+2pi, the actual contact gap has an interior derivative jump2pi²;')
    if 'UCP-cb' in ident:
        guards.append('Entropy continuity statement requires the explicit common order bounds and normalized finite tracial ancilla; no unrestricted density or typeIII trace formula.')
    admit(ident, claim, c['parents'], guards, c['remaining_obligation'],
          [A+'proof-v1.md', A+'exact-controls-receipt-v2.json', RA+'skeptical-reconstruction-v1.md',
           RA+'independent-formula-receipt-v1.json'], origin=pin(A+'typed-candidates-v2.json'),
          qualification=qualification)

geometry = read(G+'advisory-candidates-v1.json')
for c in geometry['candidates']:
    ident=c['candidate_id']; claim=c['claim']; guards=list(c['guards']); qualification=None
    extra=[]
    if 'integral-Gamma2' in ident:
        claim=claim.replace('H2=', 'cohomology H^2=').replace('integral H2 actions','integral H^2 actions')
        qualification='Cohomology H^1=Z^2,H^2=Z^2+Z/2,H^3=Z; homology H_1=Z^2+Z/2,H_2=Z^2. Smooth Nielsen lifts are distinct from the algebraic normalized line map.'
    if 'genus10' in ident:
        claim=claim.replace('the node-exchange action changes the labelled chamber.',
                            'node exchange preserves the stability chamber while changing the labelled polarization and permuting the Jacobian factors.')
        qualification='Both q and its swap force the same stable multidegree(0,0); no changed-chamber obstruction.'
    if 'modular-plane' in ident:
        claim='Complete literal polynomial restriction inventories give6/F2 and5/F3 rational planes. In full nine-direction Grassmann charts,3 outside-directrix F2 seeds lift mod4 and all4 outside-directrix F3 seeds lift mod9. Earlier fixed-Schubert-cell failures exclude only that cell; no characteristic-zero or infinite p-adic lift is claimed.'
        qualification='Independent full-chart reconstruction supersedes the old Schubert-cell exclusion and supplies two additional mod9 seeds.'
        extra=[RG+'independent-controls-v2.json', RG+'corrected-Grassmann-successor-seeds-v1.json']
    if qualification:
        guards.append(qualification)
    proofs=[p['path'] for p in c['proof_pins']]
    proofs=[str(Path(p).relative_to(ROOT)) if Path(p).is_absolute() else p for p in proofs]
    authority='source-scoped-with-reconstructed-carrier' if 'moment-spin' in ident else (
        'independently-reconstructed-computational' if 'modular-plane' in ident else 'independently-reconstructed-written')
    admit(ident,claim,c['parent_commitments'],guards,c['remaining_operands'],
          [*proofs,RG+'adjudication-recommendations-v1.json',*extra], authority=authority,
          origin=pin(G+'advisory-candidates-v1.json'),qualification=qualification)

for c in read(I+'discoveries-v1.json')['discoveries']:
    ident=c['discovery_id']; guards=[c['guards']]; extra=[]; qualification=None
    if 'Lie-resolution' in ident:
        qualification='Nonhomogeneous X->X+[X,[X,Y]] is a filtered continuous morphism, not a graded degree-zero morphism. Use the independently reconstructed complete positive filtered free adjunction.'
        guards.append(qualification);extra=[RI+'filtered-Lie-reconstruction-v1.md']
    admit(ident,c['claim'],c['affected_existing_parents'],guards,c['strongest_successor_question'],
          [I+'advisory-proof-v2.md', *c['exact_receipts'], *extra],
          origin=pin(I+'discoveries-v1.json'),qualification=qualification)

for lead in geometry['accepted_pending_followup_leads']:
    producer=G+lead['producer']
    admit(lead['id'],lead['test'],lead['parents'],
          ['Question only; existing source, receiver, field, branch, variance and native-realization guards remain operative.',
           'All original completion tests remain pending; no failed bounded chart freezes the theory.'],
          lead['test'],[producer, RG+'adjudication-recommendations-v1.json'], kind='pending-question',
          authority='accepted-pending-research-question', origin=pin(G+'advisory-candidates-v1.json'))

admit('t369-frontier-full-group-original81-CP-correspondence',
      'Can an actual CP correspondence connect fullG and original81 while preserving their stated state, expectation and generator cores, despite the faithful algebra-homomorphism PI162 obstruction?',
      ['rdic-normalized-diffuse-gamma','group-tree-path-presentation','gamma-native-finite-ancilla'],
      ['CP maps are not excluded by PI162.','Noncommuting free fibre and original81 fixed algebra must be retained.'],
      'Supply the actual bimodule/channel and both expectation/state/core diagrams; do not replace it by a faithful star embedding.',
      [A+'proof-v1.md',RA+'skeptical-reconstruction-v1.md'],kind='pending-question',authority='accepted-pending-research-question')
admit('t369-frontier-entropy-convergence-beyond-order-bounds',
      'Can the actual positive-clock angular cb approximation yield entropy convergence on an explicitly controlled unbounded-density receiver?',
      ['gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma'],
      ['The proved estimate assumes fixed positive lower and upper order bounds.','cb convergence alone does not imply unrestricted entropy convergence.'],
      'Produce an explicit energy or uniform-integrability estimate in the actual tracial receiver and test escaping mass/eigenvalue hostiles.',
      [A+'proof-v1.md',RA+'skeptical-reconstruction-v1.md'],kind='pending-question',authority='accepted-pending-research-question')
admit('t369-algebraic-real-operation-DAG-equality-fragment',
      'The declared finite rational-coefficient term DAG with c=0,f(t)=t+t^3,unique-real h,Mplus and Sminus compiles to functional semialgebraic graphs. Equality is decidable relative to effective real-closed-field quantifier elimination; exact examples and an inequivalence witness are reconstructed.',
      ['eml-generator-completeness-invariant','eml-generator-laws','hsi-polynomial-fibre-fold'],
      ['Real unique inverse only; rational effective coefficients and finite DAG.','Mplus differs from the M-law primitive; source neutral laws do not transfer.',
       'RCF decision foundation is imported; compiler execution is not a general solver execution.','No exp,Log,LambertW,complex branch,arbitrary smooth oracle or full original-operation adapter.'],
      'Supply the full registered original argument-DAG adapter and identify its largest exact decidable sublanguage without erasing argument sharing or branches.',
      [RI+'semialgebraic-term-equality-probe-v1.md',RI+'semialgebraic-and-source-guard-receipt-v1.json'],authority='written-reconstruction-with-imported-RCF-foundation')
admit('t369-collapsed-ordinal-Conduche-factorization-hostile',
      'The actual ordinal functor [2]->[1] collapsing01 fails identity reflection and has two distinct lifts of one target factorization. A generic simplicial/matching lift is not a Conduche unique-factorization witness.',
      ['compiler-general-higher-fillers','poly-work2-polynomial-extension'],
      ['Finite categorical hostile only.','Identity reflection and unique factorization are independently required source guards.','No native five/seven/higher-cell adapter or unrestricted coherator proof.'],
      'Construct the actual source/target functor on the native marked receiver and check identity reflection plus every prescribed factorization lift.',
      [RI+'semialgebraic-and-source-guard-receipt-v1.json'])

scope=read('campaign-code/theory369/execution-scope-v1.json')
parents={q['commitment_id'] for q in scope['questions']}
assert len(parents)==63
assert all(set(r['parents']) <= parents for r in records)
record_ref=freeze(RECORDS,dict(schema='ReviewedFrontierRecords-v1',records=records,
    mathematical_results=sum(r['record_kind']=='scoped-result' for r in records),
    pending_questions=sum(r['record_kind']=='pending-question' for r in records),automatic_promotions=0))
admission_ref=freeze(ADMISSION,dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',
    status='ADMITTED-SCOPED-WITH-GUARDS',automatic_promotions=0,root_mathematics=pin(NOTE),
    scope_execution_complete=False, substantive_complete_facet_coverage_still_required=True,
    decisions=[dict(id=r['id'],record_sha256=sha256(compact(r)).hexdigest(),
                    authority_class=r['authority_class'],original_parent_closed=False) for r in records]))
library_ref=freeze('atlas-deltas/theory369/reviewed-frontier-manifest-v1.json',dict(
    schema='ReviewedFrontierManifest-v1',automatic_promotions=0,
    libraries=[dict(campaign='Theory369',admission=admission_ref,records=record_ref)],
    native_execution=False,full_original_parents_pending=True))
freeze('theory369-discovery-backlog-v1.json',dict(schema='Theory369PersistentDiscoveryBacklog-v1',
    original_complete_scope=pin('campaign-code/theory369/execution-scope-v1.json'),
    inherited_parents=63,inherited_operative_pairs=1035,inherited_facets=228,
    inherited_historical_variants=1508,inherited_source_actions=46,
    new_facets=[dict(facet_id=r['id'],parents=r['parents'],question=r['remaining_operand'],
                     completion_test=r['remaining_operand'],evidence=r['evidence'],guards=r['guards'],
                     status='pending',scope_of_completed_local_result=r['statement'],
                     broad_parent_closed=False,automatic_promotions=0) for r in records],
    authoritative_records=record_ref,root_admission=admission_ref,
    complete_successor_freeze_pending=True,automatic_promotions=0))

# A single canonical pass validates the inherited physical segments and the
# final semantic digest as inputs to the new append-only mathematical delta.
chain,base=manifest_chain(ROOT,'atlas-deltas/theory368/atlas/manifest.json')
target=json.loads(base.read_bytes())
cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
for entry in chain:
    m=entry['data']
    for col in cols:
        assert len(target[col])==m['collections'][col]['parent_length']
        p=ROOT/m['deltas'][col]['path']; raw=p.read_bytes()
        assert sha256(raw).hexdigest()==m['deltas'][col]['file_sha256']
        for line in raw.splitlines():
            item=json.loads(line);assert item['collection']==col and item['ordinal']==len(target[col])
            target[col].append(item['payload'])
        assert len(target[col])==m['collections'][col]['target_length']
    target = dict(m['top_level_overlay'], **{c:target[c] for c in cols})
digest=lambda x:sha256(atlas_canonical(x).encode('ascii')).hexdigest()
old_manifest=chain[-1]['data'];assert digest(target)==old_manifest['target_semantic_digest']
parent_ids={}
for cid in parents:
    matches=[r['id'] for r in target['nodes'] if 'question' in r['id'] and r['id'].endswith('-'+cid)]
    assert matches, cid
    parent_ids[cid]=sorted(matches)[0]
add={c:[] for c in cols}
for r in records:
    add['nodes'].append(dict(r,name=r['statement'],lineage='theory369',carrier=RECORDS,
                             root_admission=admission_ref,executor=None))
    for cid in r['parents']:
        add['edges'].append(dict(id='t369-rel-'+r['id']+'-'+cid,source=r['id'],target=parent_ids[cid],
            kind='enriches-pending-receiver',strength='scoped-written' if r['record_kind']=='scoped-result' else 'question',
            guards=r['guards'],parent_commitment_id=cid,semantic_executable=False,automatic_promotions=0,
            evidence=record_ref,full_parent_closed=False,open_frontier=True))
    add['proof_routes'].append(dict(id='t369-route-'+r['id'],name=r['statement'],
        carrier=RECORDS,authority_class=r['authority_class'],evidence=r['evidence'],root_admission=admission_ref,
        semantic_executable=False,automatic_promotions=0,full_parent_closed=False,
        construction_defined=r['record_kind']=='scoped-result'))
    add['residual_signatures'].append(dict(id='t369-residual-'+r['id'],parent_ids=r['parents'],
        question=r['remaining_operand'],guards=r['guards'],status='pending',automatic_promotions=0,
        evidence=record_ref,semantic_executable=False))
meta={};deltas={}
for col in cols:
    n=len(target[col]); target[col].extend(add[col])
    assert len({r['id'] for r in target[col]})==len(target[col]), col
    path='atlas-deltas/theory369/atlas/'+col+'.jsonl'
    raw=b''.join((atlas_canonical(dict(collection=col,ordinal=n+i,payload=r))+'\n').encode('ascii')
                 for i,r in enumerate(add[col]))
    p=freeze(path,raw,raw=True)
    meta[col]=dict(parent_length=n,delta_length=len(add[col]),target_length=len(target[col]),
                   target_collection_digest=digest(target[col]))
    deltas[col]=dict(path=path,file_sha256=p['sha256'],record_count=len(add[col]))
target['active_search']='theory369-search-current-v1.json'
target['reviewed_mathematical_extension']=dict(manifest=library_ref,authority_boundary='Scoped written/source/candidate results; no new native rule or parent closure.')
target['new_counts']={c:len(add[c]) for c in cols}
target['global_counts']={c:len(target[c]) for c in cols}
atlas_ref=freeze('atlas-deltas/theory369/atlas/manifest.json',dict(format_version=2,
    parent_manifest='atlas-deltas/theory368/atlas/manifest.json',
    parent_manifest_sha256=pin('atlas-deltas/theory368/atlas/manifest.json')['sha256'],
    parent_semantic_digest=old_manifest['target_semantic_digest'],target_semantic_digest=digest(target),
    collections=meta,deltas=deltas,top_level_overlay={k:v for k,v in target.items() if k not in cols}))

# Written declarations are portable recipes, with explicit absence of a native
# binding. They do not add an executable rule to the frozen427/439 backend.
from theory253_global_index import grammar_chain
old_grammar,_=grammar_chain(ROOT,'atlas-deltas/theory368/grammar-manifest.json')
written=[dict(id='t369-written-'+r['id'],name='Theory369['+r['id']+']',arity=1,
    input_sorts=['WrittenReceiverSpecification369'],output_sort='ScopedWrittenResult369',
    receiver_record_id=r['id'],guards=r['guards'],authority_class=r['authority_class'],
    semantic_executable=False,native_binding=None,evidence=record_ref,automatic_promotions=0)
    for r in records if r['record_kind']=='scoped-result']
gpath='atlas-deltas/theory369/grammar.jsonl'
graw=b''.join((atlas_canonical(dict(ordinal=len(old_grammar)+i,payload=r))+'\n').encode('ascii') for i,r in enumerate(written))
gp=freeze(gpath,graw,raw=True);gm=read('atlas-deltas/theory368/grammar-manifest.json')
grammar_ref=freeze('atlas-deltas/theory369/grammar-manifest.json',dict(format_version=2,kind='grammar-delta',
    parent_manifest='atlas-deltas/theory368/grammar-manifest.json',parent_manifest_sha256=pin('atlas-deltas/theory368/grammar-manifest.json')['sha256'],
    parent_length=len(old_grammar),parent_target_digest=gm['target_digest'],delta_length=len(written),
    delta_path=gpath,delta_sha256=gp['sha256'],target_length=len(old_grammar)+len(written),target_digest=digest(old_grammar+written)))
freeze('theory369-mechanism-contracts-v1.json',dict(schema='ReviewedWrittenMechanismDelta-v1',
    parent_inventory=pin('theory368-mechanism-contracts-v1.json'),contracts=written,
    root_admission=admission_ref,new_native_rules=0,new_native_interfaces=0,
    new_written_contracts=len(written),automatic_promotions=0,semantic_executable=False))

cfg=copy.deepcopy(read('theory368-search-current-v3.json'))
cfg.update(schema='Theory369CurrentSearch-v1',entrypoint='apoly/atlas_search.py',
           documentation_revision='theory369-v1',immutable_configuration='theory369-search-current-v1.json',
           immutable_manual='theory369-search-manual-v1.md',manual='theory369-search-manual-v1.md',
           status='Theory369 scoped mathematical extension installed; campaign coverage/closure still in progress.',
           closing_campaign_gate=pin('theory368-closure-v2.json'),
           current_written_atlas=atlas_ref,current_written_grammar=grammar_ref,
           reviewed_frontier=dict(entrypoint='apoly/reviewed_frontier_search.py',manifest=library_ref,
                                  automatic_promotions=0,native_execution=False),
           inherited_frozen_Source_configuration=pin('theory368-search-current-v1.json'))
cfg['reviewed_frontier']['operator_dependencies']=[pin('apoly/atlas_search.py'),pin('apoly/reviewed_frontier_search.py'),pin('apoly/theory368_search.py')]
freeze('theory369-search-current-v1.json',cfg)
(ROOT/'search-current.json').write_bytes(data(cfg))
report=freeze('theory369-scoped-math-publication-v1.json',dict(schema='Theory369ScopedMathematicsPublication-v1',
    root_admission=admission_ref,records=record_ref,search_library=library_ref,atlas=atlas_ref,grammar=grammar_ref,
    global_counts={c:len(target[c]) for c in cols},new_counts={c:len(add[c]) for c in cols},
    scoped_mathematical_records=len(written),pending_new_questions=len(records)-len(written),
    new_native_rules=0,new_native_interfaces=0,automatic_promotions=0,
    substantive_complete_coverage_not_yet_claimed=True,clean_synthesis_not_yet_claimed=True))
print(json.dumps(dict(status='PUBLISHED-SCOPED-MATH',records=len(records),publication=report,
                      new_counts={c:len(add[c]) for c in cols},automatic_promotions=0),indent=2))
