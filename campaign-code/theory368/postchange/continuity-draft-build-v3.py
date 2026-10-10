"""Advisory complete successor/ledger design; writes ONLY continuity-draft-*.

The authority gate is deliberately unsatisfied. No ledger, atlas, default,
apoly, live owner or accepted successor is mutated or instantiated.
"""
from pathlib import Path
from copy import deepcopy
from hashlib import sha256
import json,sys
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;R=O.parents[2]
sys.path.insert(0,str(R/'campaign-code/theory368/scope-design'))
from common_v1 import Resolver,digest
from audit_coverage_v1 import audit
from successor_recipe_v1 import build_recipe,materialize,conservation_check,FORBIDDEN
sys.path.insert(0,str(R/'apoly'))
from research_commitments import project
def read(p):return json.loads((R/p).read_text())
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,d):
    assert n.startswith('continuity-draft-')
    with (O/n).open('x') as f:json.dump(d,f,indent=2,sort_keys=True,ensure_ascii=False);f.write('\n')
    return pin(O/n)
def ref(p,address,d):return dict(manifest=pin(p),json_pointer=address,canonical_sha256=digest(d),full_record_preserved=True)
def arr(x):return x if isinstance(x,list) else [x] if x else []
def unique(x):
    seen=set();out=[]
    for v in x:
        k=digest(v)
        if k not in seen:seen.add(k);out.append(v)
    return out

view_path='campaign-code/theory368/scope-design/assignment-view-v1.json'
view=read(view_path);opening=read(view['scopes']['opening']['path']);resolver=Resolver(view['scopes'])
packets=[
 'campaign-code/theory368/geometry/geometry-complete-coverage-v1.json',
 'campaign-code/theory368/clock-object/coverage-v2.json',
 'campaign-code/theory368/higher-history/coverage-v1.json',
 'campaign-code/theory368/review/root-receivers/coverage-v2.json']
coverage_audit=audit(packets,True)
assert coverage_audit['status']=='PASS'
coverage_audit['complete_Source_native_postpublication_not_claimed']=True
coverage_audit['authority']='Advisory full input conservation and row consistency. Mathematical root adjudication, Source/native execution and later producer watches remain pending.'
coverage_pin=save('continuity-draft-input-coverage-audit-v3.json',coverage_audit)
parent_rows={};incidences={};request_refs={};sources=[]
for p in packets:
    d=read(p);sources.append(pin(p))
    for i,x in enumerate(d['parent_attempts']):
        assert x['parent'] not in parent_rows
        parent_rows[x['parent']]=(deepcopy(x),ref(p,'/parent_attempts/'+str(i),x))
    for i,x in enumerate(d['receiver_facet_applications']):
        key=(x['parent'],x['facet_id']);assert key not in incidences
        incidences[key]=(deepcopy(x),ref(p,'/receiver_facet_applications/'+str(i),x))
    for key in ['candidate_attempts','auxiliary_attempts','manual_action_attempts']:
        for i,x in enumerate(d[key]):
            ident=x.get('facet_id') or x['request_id']
            request_refs.setdefault((key,ident),[]).append(ref(p,'/'+key+'/'+str(i),x))
assert len(parent_rows)==63 and len(incidences)==804
assert set(parent_rows)==set(view['parents'])
assert set(incidences)=={(i['parent'],f) for f,x in view['operative_facets'].items() for i in x['interpretations']}

meta_path='campaign-code/theory368/scope-design/runs/metadata-arm-v1/receipt.json'
meta=read(meta_path);assert meta['status']=='PASS' and meta['completed_requests']==298
queries={x['request_id']:x for x in meta['requests']}
def watches(parents):return {p:queries['parent.'+p]['raw'] for p in parents}
def lines(parents):return sorted({x for p in parents for x in resolver.resolve(view['parents'][p]['full_parent'])['lines']})

facets=[]
def normalize(raw,container,address,defaults=None):
    defaults=defaults or {}
    ident=raw.get('facet_id') or raw.get('id') or defaults['facet_id']
    parents=unique(arr(raw.get('parents') or raw.get('original_parents') or raw.get('parent'))+arr(defaults.get('additional_parents')))
    assert parents and set(parents)<=set(view['parents']), (ident,parents)
    missing=raw.get('remaining_operand') or raw.get('remaining') or defaults.get('remaining_operand')
    assert missing,ident
    question=raw.get('question') or defaults.get('question')
    if not question:
        question='Can the actual '+defaults['title']+' producer extend to the original named receivers, supplying '+ '; '.join(str(x) for x in arr(missing))+'?'
    evidence=unique(arr(raw.get('evidence') or raw.get('full_proof_and_receipts') or raw.get('proof_refs'))+arr(defaults.get('evidence')))
    assert evidence,ident
    guards=arr(raw.get('guards'))+arr(defaults.get('guards'))
    assert guards,ident
    test=raw.get('completion_test') or raw.get('test') or defaults.get('completion_test') or ('Construct the declared actual receiver comparison on the complete question, with all coefficient, grading, variance, domain, branch, retained-choice and native guards; explicitly address: '+ '; '.join(str(x) for x in arr(missing))+'. Local examples leave broader parents pending.')
    x=dict(schema='Theory368AdvisoryNormalizedFacet-v1',facet_id=ident,title=raw.get('title') or defaults.get('title') or ident,
        question=question,completion_test=test,statement=raw.get('statement') or raw.get('new_scoped_result') or raw.get('additional_discovery') or defaults.get('statement'),
        remaining_operand=deepcopy(missing),guards=deepcopy(guards),evidence=evidence,
        parents=parents,full_parent_closed=False,automatic_promotions=0,status='pending',
        source_authority=raw.get('authority') or defaults.get('authority') or 'Advisory written/finite receiver mathematics, pending root decision.',
        mathematical_authority='candidate pending root receiver-local adjudication',
        full_source_record=ref(container,address,raw),full_original_source_fields_preserved=True,
        original_parent_bindings={p:dict(full_original_parent_ref=view['parents'][p]['full_parent'],original_question=view['parents'][p]['question'],original_completion_test=view['parents'][p]['completion_test']) for p in parents},
        registered_producer_commitment_ids=unique(arr(raw.get('registered_producer_commitment_ids'))+arr(raw.get('producer_watches',{}).get('commitment_ids'))+parents),
        watch_lines=unique(arr(raw.get('watch_lines'))+arr(raw.get('producer_watches',{}).get('lines'))+lines(parents)),
        watch_inputs=unique([e['path'] for e in evidence if 'path' in e]+arr(raw.get('producer_watches',{}).get('inputs'))),
        actual_current_metadata_watches=watches(parents),
        watch_authority='Actual standalone metadata query only; full Source/native and later post-publication producer watches remain pending.',
        reopening_conditions=deepcopy(raw.get('reopening_conditions') or arr(missing)),
        first_origin_from_later_visibility_claimed=False,native_receiver_inferred=False,
        original_all63_broader_parents_pending=True,root_review_required=True)
    if defaults.get('attachment_rationale'):x['additional_parent_receiver_rationale']=defaults['attachment_rationale']
    if 'specific_receiver_notes' in raw:x['specific_receiver_notes']=deepcopy(raw['specific_receiver_notes'])
    if 'additional_successor_questions' in raw:x['additional_successor_questions']=deepcopy(raw['additional_successor_questions'])
    facets.append(x)

geo_path='campaign-code/theory368/geometry/final-advisory-packet-v1.json';geo=read(geo_path);sources.append(pin(geo_path))
assert len(geo['science_components'])==len(geo['persistent_new_debt'])==7
for i,(raw,c) in enumerate(zip(geo['persistent_new_debt'],geo['science_components'])):
    extra=list(c['metadata']['affected_parent_ids']);rationale={}
    if c['slug']=='naive-Q-power-naturality-obstruction':
        extra+=['t356-source-filtration','t356-source-inseparable','poly-work2-polynomial-extension','categorical-moment-floer-adapter','object-variety-law-adapter','poly-affine-period-compactification','poly-snc-integral-weight-comparison']
        rationale={p:'The new actual Q->X singular-cochain producer fails only the naive doubling naturality square on a marked beta/B cell. This parent needs an actual topological/variety/retained-choice map; a different non-scalar Q action and literal Q/V or field comparisons remain missing.' for p in extra}
    remaining=deepcopy(c['debt']);guards=deepcopy(c['guards'])
    supplement=[]
    if c['slug']=='naive-Q-power-naturality-obstruction':
        supplement=[
          'Construct actual marked Q_m actions and the singular/cohomological naturality square against actual f_m on X; retain all eighty boundary columns, the primitive full95 lattice, all3998 chain columns, and all marked products, rather than only the one negative beta/B test.',
          'Use the correct coefficient-indexed complexes: original rho pulls back to rho^m; rho cup rho is ordinary. Arithmetic characteristic-two Frobenius is only a power-of-two operation. Supply separate ordinary/twisted, topological/field and Q/V comparisons rather than casting their actions.',
          'Construct higher retained-choice/naturality coherence under actual root/path/collar/pinch changes and transferred operations. Native geometric/algebraic/motivic H3, equivariant and categorical/Floer comparisons require their own producer maps.']
        remaining+=supplement
        guards+=['The strict singular pullback remains valid; only the declared naive doubling action is excluded. Different non-scalar Q action, correct coefficient variance, complete boundary matrix and higher retained-choice maps remain pending.']
    normalize(raw,geo_path,'/persistent_new_debt/'+str(i),dict(facet_id='t368-'+c['slug'],title=c['title'],remaining_operand=remaining,statement=c['metadata']['statement'],guards=guards,evidence=c['proof'],additional_parents=extra,attachment_rationale=rationale))
    facets[-1]['full_science_component_record']=ref(geo_path,'/science_components/'+str(i),c)
    if supplement:facets[-1]['additional_successor_questions']=supplement

clock_path='campaign-code/theory368/clock-object/new-discovered-facets-v2.json';clock=read(clock_path);sources.append(pin(clock_path))
for i,raw in enumerate(clock['new_discovered_facets']):normalize(raw,clock_path,'/new_discovered_facets/'+str(i))
higher_path='campaign-code/theory368/higher-history/science-components-v1.json';higher=read(higher_path);sources.append(pin(higher_path))
for i,raw in enumerate(higher['new_discovered_facets']):normalize(raw,higher_path,'/new_discovered_facets/'+str(i))
signed_path='campaign-code/theory368/review/root-receivers/discovered-facet-v2.json';signed=read(signed_path);sources.append(pin(signed_path))
normalize(signed,signed_path,'',dict(evidence=signed['additional_evidence']))
contact_path='campaign-code/theory368/review/conditioned-halo/new-discovered-facets-v1.json';contact=read(contact_path);sources.append(pin(contact_path))
contact_key='facets' if 'facets' in contact else 'new_discovered_facets'
for i,raw in enumerate(contact[contact_key]):normalize(raw,contact_path,'/'+contact_key+'/'+str(i))

root_base='campaign-code/theory368/root/'
support_pin=pin(O/'continuity-draft-receiver-support-v1.md')
root_specs=[
 dict(facet_id='t368-actual-topological-power-boundary-matrix',title='Actual original-poly power maps and primitive boundary matrix',
   question='Can the actual original-poly all-integer power maps be transported through named object, metric, affine-jet and retained-choice/compiler receivers while preserving the full eighty-boundary matrix rather than replacing it by local Jacobian degree?',
   statement='Actual cellular f_m has boundary-block determinant m^104 and full constant-coefficient top determinant m^116 when3 does not divide m; for3 dividing m the eighty boundary images vanish. On each cell its local affine Jacobian is m^d, which does not determine that global marked attachment action.',
   parents=['t356-source-inseparable','t356-source-filtration','poly-work2-polynomial-extension','compiler-global-retained-choice','retained-splitting-parallel-transfer','object-variety-law-adapter','object-jacobian-metric-gamma-rdic','poly-affine-metric-distortion','376-eml-affine-jet'],
   remaining_operand=['Actual marked comparison/naturality maps into each named object/variety/metric/native affine-jet receiver; retain orientations, branches, lattice and full attachment data.','No local derivative/Jacobian or coordinate degree may stand for an all95/fullmetric/field/heat comparison.'],
   guards=['Original grid3 three-skeleton X over Z, no attached C4; literal all-m signed cellular maps and primitive root79 boundary quotient.','Genuine grid3m cover differs from the self-map. Local affine cell metric/jet statements are stratified, not a global smooth/Kähler or native EML service.'],
   evidence=[pin(root_base+x)for x in ['actual-topological-power-Frobenius-proof-v1.md','actual-power-exact-receipt-v3.json','actual-power-authority-qualification-v1.json']]+[support_pin]),
 dict(facet_id='t368-characteristic-two-Milnor-Frobenius-nonnaturality',title='Universal faithful Milnor/Frobenius naturality obstruction',
   question='Which changed actual receiver or action can retain the full95 integral poly classes after the proof that no faithful degree-preserving characteristic-two Milnor embedding can intertwine original torus doubling with arithmetic Frobenius?',
   statement='Arithmetic Frobenius is scalar8 on Milnor degree3, while beta1(f2(B0))=1 differs from scalar8. Injectivity excludes every such equivariant graded embedding, independently of the polynomial marking; a different non-scalar action remains a research question.',
   parents=['t356-source-inseparable','t356-source-filtration','poly-work2-polynomial-extension','compiler-global-retained-choice','retained-splitting-parallel-transfer','object-variety-law-adapter'],
   remaining_operand=['An actual changed field/action/topological comparison and coherent full marked naturality square; no scalar regrading or relabelled Cartier map.','Actual named geometric/cochain/Galois or crystalline producer if those receivers are used.'],
   guards=['Arithmetic Frobenius iterates in F2(t0,t1,t2,t3) are powers of2 only; other m grading comparisons are formal.','Target Milnor ring is truncated above3. Ordinary Frobenius killing differentials, Cartier fixing log classes and projective crystalline Frobenius remain distinct operations.'],
   evidence=[pin(root_base+x)for x in ['actual-topological-power-Frobenius-proof-v1.md','actual-power-authority-qualification-v1.json','actual-power-exact-receipt-v3.json']]),
 dict(facet_id='t368-fixed-projective-Witt-coefficient-limit',title='Actual fixed-projective Witt coefficient completion',
   question='Can the actual fixed-finite-cut perfect projective Witt coefficient tower be extended to a named non-split original filtered/prismatic comparison and controlled geometric or solid limit without erasing its pro-zero kernel transitions?',
   statement='For fixed r,s and a=s(r-i)>0, actual reductions [W_n->p^a W_n] have pro-zero K_n with stabilized coordinates multiplying byp, stable surjective Q_n, and derived limit the complete cone with zero kernel and W_a quotient. D^i projective pullbacks commute with the tower.',
   parents=['prismatic-filtered-native-receiver','t356-source-filtration'],
   remaining_operand=['Actual non-split native filtered/Rees producer and functorial comparison.','Varying Nygaard cuts, compatible geometric perfectoid tower or solid tensor-limit bridge require their own actual objects and perfectness/descent maps.'],
   guards=['Actual supplied projective geometric receiver, complete Witt DVR and perfect residue field, fixed finite r,s, retained sigma twists.','Coefficient completion is not infinite Nygaard iteration or arbitrary geometric tensor-limit exchange; arithmetic Fp tests do not replace the actual geometric residue field.'],
   evidence=[pin(root_base+x)for x in ['Witt-complete-projective-cones-v1.md','Witt-limit-transition-receipt-v1.json','nygaard-completion-source-adjudication-v1.json','nygaard-perfection-completion-238-268-v1.tex']]),
 dict(facet_id='t368-literal-refined-cover-integral-transfer',title='Genuine original-poly refined cover and integral transfer',
   question='Can the actual grid6-to-grid3 integral finite-index P/T correspondence enter the original Work2, loop/group and retained-choice receivers while preserving its deck action, changed top lattice and no-integral-section obstruction?',
   statement='Actual degree16 (Z/2)^4 cover has PT=16id and TP=sum deck on all signed cellular addresses, with top ranks1299 versus84; H1 map2id has no integral section. This is a genuine cover, distinct from original f2.',
   parents=['discrete-lie-boundary-building','t356-source-filtration','poly-work2-polynomial-extension','group-tree-path-presentation','ordered-circuit-work2-relift','retained-splitting-parallel-transfer','poly-affine-metric-distortion'],
   remaining_operand=['Actual original Work2/group/metric/native maps with marked coefficients, indices and deck actions.','Property-T/ICC arithmetic lattice, cocycles and equivariant building/boundary arrows remain separate actual producers.'],
   guards=['Integral increasing-axis cellular orientations, grid6 full preimage, deck translations by3 and all wrap seams.','No inverse16, ordinary-integral splitting or false equal-lattice cast; general m cover is written, literal m2 receiver is executed.'],
   evidence=[pin(root_base+x)for x in ['literal-refined-cover-integral-transfer-proof-v1.md','literal-cover-transfer-receipt-v1.json','literal-cover-root-adjudication-v1.json']]),
 dict(facet_id='t368-original-sign-derived-coefficient-comparison',title='Actual original integral sign system and derived cover',
   question='Can the complete actual original rho local-system complex and signed refined-cover maps be extended to coherent native twisted/derived/exterior and retained-choice comparisons without erasing coefficient product variance or homology/cohomology torsion?',
   statement='Original rho homology is Z/2,(Z/2)^3,(Z/2)^3,Z81; cohomology is0,Z/2,(Z/2)^3,Z81 plus(Z/2)^3. Derived F2 ranks1,4,6,84 retain top homological Tor; actual signed PT=16id and TP=sum(-1)^a0 deck. Rho cup rho is ordinary, not a unital rho ring.',
   parents=['discrete-lie-boundary-building','t356-source-filtration','t356-source-inseparable','poly-work2-polynomial-extension','exterior-schreyer-general-transfer','retained-splitting-parallel-transfer'],
   remaining_operand=['Actual arbitrary character-indexed native coefficient/cochain/derived comparison, retained cup and transfer maps.','Full integral exterior/right-module and filtered group/building receiver producers; mod3 rank agreement is not a map.'],
   guards=['Based rho has axis0 monodromy-1; original X has no C4. Pullback to grid6 is trivial with explicit gauge.','Top integral homology is free; top cohomology contains(Z/2)^3. Top mod2 Tor warning is homological, not an extra top cohomology Tor. No inverse16 or ordinary rho ring cast.'],
   evidence=[pin(root_base+x)for x in ['original-signed-local-system-cover-derived-proof-v2.md','original-twisted-cover-receipt-v2.json','original-twist-homology-variance-qualification-v1.json']]),
 dict(facet_id='t368-affine-period-local-Hamiltonian-moment-graph',title='Actual affine integral-period Hamiltonian moment charts',
   question='Can the actual simple-root/coordinate moment charts on V and their correctly signed Lagrangian action graphs be joined to a declared global categorical/Floer/compiler or original period/metric/object receiver, retaining distinct forms and all missing response operands?',
   statement='Actual punctured-polydisk tori have beta_v or coordinate unit periods, Hamiltonian mu=|z|²/2, and dimension9 Lagrangian action graph in dimension18 with shared-covector composition. A literal phase rotation exits V globally.',
   parents=['categorical-moment-floer-adapter','compiler-global-retained-choice','retained-splitting-parallel-transfer','object-variety-law-adapter','object-jacobian-metric-gamma-rdic','ricci-integral-period-heat-bridge','poly-affine-metric-distortion','poly-log-metric-cell-adapter'],
   remaining_operand=['Actual global carrier and compatible retained Kähler/metric forms; same-open original period/metric/native comparison.','Branes, Maslov/spin/local systems, Novikov coefficients, common potential, disk/quilt counts, continuation/descent and named categorical response.'],
   guards=['Actual V is nonproper; root embeddings, positive radii, local forms and orientations retained. Betti2pi-i normalization is complex, unnormalized log form is Q-defined.','Source closed connected spin unobstructedness theorem does not apply to the open charts; no global Hamiltonian action, compact RCD/Kähler, ordinary positive-codimension Chow or Hodge-cycle claim.'],
   evidence=[pin(root_base+x)for x in ['affine-period-local-Hamiltonian-moment-proof-v1.md','local-moment-exact-receipt-v1.json','moment-source-adjudication-v1.json']])
]
root_spec_pin=save('continuity-draft-root-six-facets-v3.json',dict(schema='Theory368AdvisoryRootSixFacetDesign-v1',automatic_promotions=0,adjudicated_by=None,facets=root_specs,authority='Normalization/receiver application proposal; no root promotion.'))
for i,raw in enumerate(root_specs):normalize(raw,root_spec_pin['path'],'/facets/'+str(i))
prefix_path='campaign-code/theory368/recurrent/final-preparation/prefix-observation-cross-paper-probe-v1.json';prefix=read(prefix_path);sources.append(pin(prefix_path))
normalize(prefix,prefix_path,'',dict(facet_id='t368-compatible-prefix-no-universal-negative-event-certificate',
    title='Compatible finite histories do not certify future event nonoccurrence',
    question='Can complete actual initialized physical observation maps and valid continuation constraints turn compatible finite marked-clock history observers into an effective receiver interface without falsely deciding nonoccurrence of every future event from a fixed prefix?',
    statement=prefix['new_advisory_result'],additional_parents=prefix['suggested_original_parents'],evidence=[pin(prefix_path)]+[z['excerpt'] for z in prefix['source_spans']]))

ricci_spec=dict(facet_id='t368-contact-Ricci-exact-spectral-trajectory',
 title='Actual contact Ricci trajectory with exact original-Gamma spectral evolution',
 question='Can the actual all-time compact nilmanifold Ricci/Gamma spectral trajectory be compared to the original integral-period, normalized spectral probability, RDIC, full object-metric and Work2 receivers using native marked maps and the complete connection tensor?',
 completion_test='Construct actual original marked chain/cochain and heat/Gamma intertwiners preserving units, traces, fixed algebras, seams and retained anisotropy. Track exact branch crossing and large-time rate across the full trajectory. Treat geometric Ricci time and Gamma channel time separately; retain every original broad completion test.',
 statement='On the same compact marked Heisenberg nilmanifold, h=(1+12t)^(1/3) gives actual unnormalized Ricci flow g_ell(t)=h ell² dx²+h ell^(-2)dy²+(4/h)(dc-xdy)². Its exact gap is min(4pi²min(ell²,ell^(-2))/h,pi²h+2pi/h); ell=1 rises then falls, ell=2 falls, despite the same determinant, periods, volume and Ricci eigenvalues at each t. The actual original Gamma subordinate gap is Psi(lambda_ell(t)), with large-time order (1+12t)^(-1/6) and anisotropy-dependent coefficient.',
 parents=['ricci-integral-period-heat-bridge','ricci-normalized-spectral-trace-choice','ricci-spectral-rdic-bridge','object-jacobian-metric-gamma-rdic','rdic-normalized-diffuse-gamma','work2-original-nonuniform-radius'],
 remaining_operand=['Actual original angular/deck/fullmetric heat comparison, original units and nonscalar E81 fixed-expectation adapter; the literal scalar Haar receiver supplies no such intertwiner.','Actual native Work2/marked chain-cochain or physical recorder maps. Entropy/trace trajectory and central-sector comparison require their own declared receiver; no entropy optimum follows.'],
 guards=['Same compact lattice with x seam shear; contact form dc-xdy, full retained metric tensor and normalized Haar probability. Smooth positive all finite geometric t>=0.','For each frozen geometric t, Gamma channel time u gives an autonomous conservative normal Markov receiver; t is not u and no cross-t semigroup law or nonautonomous evolution is asserted.','Unnormalized Ricci flow, not normalized RF. No entropy optimum, original angular isometry, nonscalar E81 expectation, sampled clock, Kähler/Hodge cycle or arbitrary-collapse classification.','All-time geometry and exact spectral proof are written; finite symbolic receipt corroborates the stated calculations and is not a Lean kernel proof.'],
 evidence=[pin('campaign-code/theory368/postchange/'+x) for x in ['contact-Ricci-spectral-trajectory-proof-v1.md','contact-Ricci-independent-goal-v1.json','contact-Ricci-exact-receipt-v1.json','contact_Ricci_exact_v1.py']]+[pin('campaign-code/theory368/review/conditioned-halo/contact-nilmanifold-Gamma-heat-proof-v1.md')],
 status='pending',full_parent_closed=False,automatic_promotions=0,
 later_watched_producer_pass_required_for_all63=True,
 specific_receiver_notes={
  'ricci-integral-period-heat-bridge':'Integral connection periods remain fixed while actual all-time heat gaps distinguish anisotropy, strengthening the finite integral-period/heat separation with a trajectory. Original 2610.01643 and marked angular comparison remain missing.',
  'ricci-normalized-spectral-trace-choice':'Same normalized Haar probability is an actual all-time trace, whereas geometric volume grows2sqrt(h). Equal normalized probabilities do not imply equal spectral gap or monotonicity; original fixed trace/expectation adapter remains missing.',
  'ricci-spectral-rdic-bridge':'Actual self-adjoint closed compact heat generator and original Gamma functional calculus give a normal conservative Markov channel for each fixed t and exact L2 mixing exponent. Original non-scalar fixed algebra and normalized angular/deck units remain missing.',
  'object-jacobian-metric-gamma-rdic':'At each t the two metrics retain identical determinant4h, volume2sqrt(h), periods and Ricci eigenvalues, but different exact Gamma/heat gaps. The full tensor and central-sector seam carry additional object law data.',
  'rdic-normalized-diffuse-gamma':'Commutative diffuse L-infinity Haar probability and actual Gamma channel supply a normalized normal receiver at frozen t. A comparison to the original E81 receiver and entropy optimum remains unproved.',
  'work2-original-nonuniform-radius':'The already proposed compact contact fulltensor receiver now varies along an exact Ricci trajectory. An original Work2/source-radius native map and units are still required; the shared contact carrier does not construct them.'})
ricci_pin=save('continuity-draft-contact-Ricci-facet-v3.json',dict(schema='Theory368AdvisoryContactRicciFacet-v1',automatic_promotions=0,adjudicated_by=None,facet=ricci_spec))
normalize(ricci_spec,ricci_pin['path'],'/facet')
sources.append(ricci_pin)
assert len(facets)==42 and len({x['facet_id'] for x in facets})==42
assert not set(x['facet_id'] for x in facets)&set(view['facet_records'])
facet_doc=dict(schema='Theory368AdvisoryCompleteNormalizedDiscoveryFacets-v1',automatic_promotions=0,
    authoritative=False,root_adjudication_required=True,facets=facets,
    origin_sources=unique(sources+[root_spec_pin,support_pin]),
    normalized_counts=dict(geometry=7,clock=14,higher=10,signed_power=1,contact=2,root_math=6,trajectory_prefix=1,contact_Ricci=1),
    all_original_scope_and_historical_fields_retained=True,full_Source_native_postpublication_pending=True)
facets_pin=save('continuity-draft-all-new-facets-v3.json',facet_doc)

by_parent={p:[] for p in view['parents']}
for i,f in enumerate(facets):
    for p in f['parents']:by_parent[p].append((i,f))
append_proposals=[]
for cid in sorted(view['parents']):
    parent,rowref=parent_rows[cid];old=view['parents'][cid]
    assert parent['original_question']==old['question'] and parent['completion_test']==old['completion_test']
    applications=[]
    for (p,fid),(row,rref) in sorted(incidences.items()):
        if p!=cid:continue
        a=row['substantive_attempt']
        applications.append(dict(facet_id=fid,automatic_promotions=0,full_raw_facet_preserved=True,
            original_full_interpretation_ref=row['full_original_interpretation_ref'],
            all_historical_variants_consulted=row['all_historical_variants_consulted'],
            current_interpretation_notes=a['receiver_local_work'],current_remaining_operand=deepcopy(a['remaining_operand']),
            current_receiver_guards=deepcopy(row['preserved_guards']),
            theory368_advisory_application_ref=rref,actual_current_parent_watch=parent['actual_current_watch'],
            source_and_watch_authority='Standalone metadata watches plus advisory mathematical applications; root final Source/native/postpublication receipt remains pending.',
            current_root_adjudication=None,full_parent_closed=False))
    old_count=len(applications)
    for i,f in by_parent[cid]:
        applications.append(dict(facet_id=f['facet_id'],automatic_promotions=0,full_raw_facet_preserved=True,
            full_new_facet_ref=ref(facets_pin['path'],'/facets/'+str(i),f),
            question=f['question'],completion_test=f['completion_test'],additional_successor_questions=deepcopy(f.get('additional_successor_questions',[])),current_interpretation_notes=f.get('specific_receiver_notes',{}).get(cid) or ('For the full original question '+old['question']+' the changed actual producer supplies: '+str(f['statement'])),
            current_remaining_operand=deepcopy(f['remaining_operand']),current_receiver_guards=deepcopy(f['guards']),
            registered_producer_commitment_ids=deepcopy(f['registered_producer_commitment_ids']),
            producer_watch_lines=deepcopy(f['watch_lines']),producer_watch_inputs=deepcopy(f['watch_inputs']),
            actual_current_parent_watch=f['actual_current_metadata_watches'][cid],
            original_full_parent_ref=old['full_parent'],root_receiver_application_pending=True,
            current_root_adjudication=None,current_authority='Candidate; root decision and later watched-producer pass pending.',
            full_parent_closed=False))
    fields=dict(current_facet_receiver_interpretations=applications,
        complete_theory368_owner_application_refs=[rowref],
        current_parent_remaining_operand_from_theory368_advisory=[deepcopy(parent['substantive_attempt']['remaining_operand'])]+[deepcopy(f['remaining_operand']) for _,f in by_parent[cid]],
        complete_theory368_new_discovery_questions=[dict(facet_id=f['facet_id'],question=f['question'],completion_test=f['completion_test'],additional_successor_questions=deepcopy(f.get('additional_successor_questions',[])),full_facet_ref=ref(facets_pin['path'],'/facets/'+str(i),f)) for i,f in by_parent[cid]],
        actual_theory368_metadata_watch_refs=[parent['actual_current_watch']],
        theory368_final_Source_native_postpublication_pass_pending=True)
    assert not FORBIDDEN&set(fields)
    append_proposals.append(dict(commitment_id=cid,full_original_parent=old['full_parent'],full_original_question=old['question'],completion_test=old['completion_test'],append_fields=fields,old_operative_incidence_count=old_count,new_facet_parent_binding_count=len(by_parent[cid]),full_original_broader_parent_pending=True))
assert sum(x['old_operative_incidence_count'] for x in append_proposals)==804
new_binding_count=sum(x['new_facet_parent_binding_count'] for x in append_proposals)
additions=dict(schema='Theory368AdvisorySuccessorAdditions-v1',target_authorized_schema='Theory368RootSuccessorAdditions-v1',
    automatic_promotions=0,adjudicated_by=None,root_authority_gate_satisfied=False,
    parents=append_proposals,new_discovered_facets=facets,scope_metadata_overrides={},
    original_scope=view['scopes']['opening'],complete_assignment=pin(view_path),input_coverage=coverage_pin,
    root_required_finalizations=['Review every local claim and supported parent attachment; replace pending current adjudications with actual root decisions.','Attach actual all293 full Source/native and post-publication watched-producer/receiver passes.','Publish actual atlas/grammar/coordinate dispositions.','Bind actual final ledger prefix, complete Theory368 closure and clean committed baseline before opening369.'],
    no_broader_parent_closed=True,all_current_interpretations_append_required=True,
    inherited_804_receiver_incidences=804,new_facet_parent_bindings=new_binding_count)
additions_pin=save('continuity-draft-successor-additions-v3.json',additions)

# Exercise the portable recipe without satisfying its explicit root seal.
# Its candidate interpretation append is tested, but its accepted-facet branch
# remains disabled. The main root later calls build_recipe(root_sealed_additions).
recipe=build_recipe();rb={x['commitment_id']:x for x in recipe['parents']}
for p in append_proposals:rb[p['commitment_id']]['append_fields']=deepcopy(p['append_fields'])
recipe['new_discovered_facets']=deepcopy(facets)
recipe['advisory_additions']=additions_pin
recipe['authority']='Advisory lossless preview only. root_adjudication remains None, so the accepted-facet branch is not exercised or authorized.'
assert recipe['root_adjudication'] is None
recipe_pin=save('continuity-draft-lossless-recipe-v3.json',recipe)
conserved=conservation_check(recipe);preview=materialize(recipe)
assert 'new_discoveries_from_theory368' not in preview
prior_by={x['commitment_id']:x for x in opening['questions']};new_by={x['commitment_id']:x for x in preview['questions']}
for cid,old in prior_by.items():
    new=new_by[cid];assert new['question']==old['question'] and new['completion_test']==old['completion_test']
    new_rows=new['current_facet_receiver_interpretations'][len(old.get('current_facet_receiver_interpretations',[])):]
    assert len(new_rows)==sum(1 for p,_ in incidences if p==cid)+len(by_parent[cid])
    assert {r['facet_id'] for r in new_rows}=={f for p,f in incidences if p==cid}|{f['facet_id'] for _,f in by_parent[cid]}
conserved.pop('new_root_accepted_facets',None)
conserved.update(authority='Pure append/conservation preview with root seal unsatisfied; no accepted new facet or campaign closure.',
    root_accepted_new_facets=0,proposed_new_facets=42,original_current_receiver_incidences_preserved=804,
    new_facet_parent_interpretations_complete=new_binding_count,recipe=recipe_pin,advisory_additions=additions_pin,
    all_1508_historical_variants_and_8991_occurrences_in_original_scope_untouched=True,
    authorized_materializer_accepted_facet_branch_unexecuted=True)
conservation_pin=save('continuity-draft-lossless-conservation-v3.json',conserved)

# Event proposals are isolated data, never appended. One changed-input event
# precedes all63 attempts so writing order cannot reopen earlier passes.
ledger_path=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger_path.read_bytes();events=[json.loads(x) for x in raw.splitlines()]
state=project(events);assert len(events)==835
assert {p for p,x in state.items() if x['status']!='closed'}==set(view['parents'])
scope=read('campaign-code/theory368/execution-scope-v1.json');seq=len(events)+1
change=dict(schema='ResearchCommitmentEvent-v1',event='change',sequence=seq,scope_id=scope['scope_id'],automatic_promotions=0,
    reason='Proposed frozen Theory368 mathematical, source, metadata and verifier producer changes before complete receiver revisits; root final adjudication/publication required.',
    evidence=[facets_pin,coverage_pin,support_pin],
    changes=dict(lines=sorted({x for f in facets for x in f['watch_lines']}|{'search','literature','atlas'}),inputs=unique([e['path'] for f in facets for e in f['evidence'] if 'path'in e]+[facets_pin['path']]),commitment_ids=sorted({p for f in facets for p in f['parents']})),
    advisory_only=True,root_append_authorized=False)
attempts=[]
for cid in sorted(view['parents']):
    seq+=1;row,rowref=parent_rows[cid];old=state[cid];a=row['substantive_attempt']
    assert row['original_question']==old['question'] and row['completion_test']==old['completion_test']
    residual_next=deepcopy(a['remaining_operand'])
    if not isinstance(residual_next,str):residual_next=json.dumps(residual_next,ensure_ascii=False)
    questions=[f['question'] for _,f in by_parent[cid]]
    next_action='Retain and address the complete original question: '+old['question']+' Current receiver-local residual: '+residual_next
    if questions:next_action+=' Also execute every newly attached facet question: '+' '.join(questions)
    supplementary=[q for _,f in by_parent[cid] for q in f.get('additional_successor_questions',[])]
    if supplementary:next_action+=' Execute all supplementary questions too: '+' '.join(str(q) for q in supplementary)
    ev=unique(a['evidence']+[pin(x['manifest']['path'])for x in [rowref]]+[facets_pin,coverage_pin,row['actual_current_watch']])
    attempt=dict(schema='ResearchCommitmentEvent-v1',event='attempt',sequence=seq,scope_id=scope['scope_id'],automatic_promotions=0,
        commitment_id=cid,question_addressed=old['question'],completion_test_addressed=old['completion_test'],outcome='partial',
        result=a['receiver_local_work'],evidence=ev,next_action=next_action,
        proposed_new_producer_receiver_applications=[dict(facet_id=f['facet_id'],receiver_question=old['question'],actual_new_mathematics=f['statement'],receiver_specific_notes=f.get('specific_receiver_notes',{}).get(cid),remaining_operand=f['remaining_operand'],guards=f['guards'],root_review_and_later_watch_pending=True) for _,f in by_parent[cid]],
        atlas_disposition=dict(status='candidate',authority='Advisory local constructions/source/metadata receipts pending root final atlas disposition; publication not claimed.',evidence=coverage_pin),
        revisit_triggers=unique(old['watch_lines']+old['watch_inputs']+[f['facet_id'] for _,f in by_parent[cid]]),
        changes=dict(lines=[],inputs=[],commitment_ids=[]),full_original_parent_ref=view['parents'][cid]['full_parent'],
        complete_current_owner_application_ref=rowref,actual_current_metadata_parent_watch=row['actual_current_watch'],
        every_original_facet_receiver_application_refs=[rref for (p,_),(_,rref) in sorted(incidences.items()) if p==cid],
        complete_new_facet_refs=[ref(facets_pin['path'],'/facets/'+str(i),f) for i,f in by_parent[cid]],
        full_parent_closed=False,remaining_full_question=old['question'],original_registered_next_action=old.get('original_registered_next_action')or old['next_action'],
        advisory_only=True,root_append_authorized=False,
        pending_final_current_watched_producer_pass=True,full_Source_native_postpublication_pending=True)
    attempts.append(attempt)
projected=project(events+[change]+attempts)
assert all(projected[p]['status']=='partial' for p in view['parents'])
assert all(projected[p]['attempts'][-1]['sequence']>projected[p]['revisit_after'] for p in view['parents'])
event_pin=save('continuity-draft-ledger-event-proposals-v3.json',dict(schema='Theory368AdvisoryLedgerAppendProposal-v1',automatic_promotions=0,
    authoritative=False,root_append_authorized=False,current_prefix=dict(path='discovery-frontier/commitments-v1.jsonl',bytes=len(raw),sha256=sha256(raw).hexdigest(),events=len(events)),
    proposed_change_event=change,proposed_attempt_events=attempts,proposed_final_event_count=seq,
    broad_parent_closures=0,exact_original_questions_preserved=63,
    pending_root_gates=['Receiver-local adjudication of all new producer applications','Actual final atlas publication/disposition','Full Source293/native and post-publication current watches','Actual root ledger append and complete successor baseline'],
    not_a_closure_receipt=True))
save('continuity-draft-final-advisory-v3.json',dict(schema='Theory368CompleteContinuityDraftAdvisory-v1',status='PASS-advisory',automatic_promotions=0,
    coverage=coverage_pin,normalized_all_new_facets=facets_pin,proposed_additions=additions_pin,
    lossless_recipe=recipe_pin,conservation=conservation_pin,ledger_proposals=event_pin,
    counts=dict(original_parents=63,old_operative_incidences=804,old_unique_operative_facets=179,full_historical_variants=1508,new_facets=42,new_facet_parent_bindings=new_binding_count,proposed_partial_attempts=63),
    root_authority_gate_satisfied=False,actual_ledger_mutations=0,atlas_promotions=0,Source_instances=0,
    complete_Source_native_postpublication_pending=True,official_closure_pending=True,successor_not_published_or_opened=True,
    helper_gap='successor_recipe_v1 automatically appends accepted facet records after root seal, but every new current_facet_receiver_interpretations binding must be supplied explicitly in append_fields; draft includes them all.',
    all_broader_parents_pending=True))
print(dict(status='PASS-advisory',parents=63,old_incidences=804,new_facets=42,new_bindings=new_binding_count,proposed_attempts=63,ledger_mutations=0))
