#!/usr/bin/env python3
"""Freeze a bounded, pre-source Theory417 sentinel; no authority mutations."""
import hashlib
import json
import pathlib
import subprocess
from datetime import datetime, timezone
from fractions import Fraction as Q

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / 'campaign-code/theory417/blind'
BASE = 'ad4372638101a30f75f06b492691cc88486cdb94'
STAMP = datetime.now(timezone.utc).isoformat()
CLIENTS = ['classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid']

def digest(b):
    return hashlib.sha256(b).hexdigest()

def pin(path):
    b = (ROOT/path).read_bytes()
    old = subprocess.check_output(['git', 'show', BASE+':'+path], cwd=ROOT)
    assert old == b, 'Baseline content changed: '+path
    return {'path': path, 'bytes': len(b), 'sha256': digest(b), 'baseline_equal': True}

def dump(name, data):
    p = OUT/name
    assert not p.exists(), 'Frozen output already exists: '+str(p)
    p.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    return {'path': str(p.relative_to(ROOT)), 'bytes': p.stat().st_size,
            'sha256': digest(p.read_bytes())}

def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def trace(a):
    return sum(a[i][i] for i in range(len(a)))

def rank(a):
    a = [list(map(Q,row)) for row in a]
    piv = 0
    for col in range(len(a[0])):
        p = next((r for r in range(piv,len(a)) if a[r][col]),None)
        if p is None: continue
        a[piv],a[p] = a[p],a[piv]
        x = a[piv][col]; a[piv] = [v/x for v in a[piv]]
        for r in range(len(a)):
            if r != piv:
                x = a[r][col]
                a[r] = [u-x*v for u,v in zip(a[r],a[piv])]
        piv += 1
    return piv

core_paths = [
    'AGENTS.md', 'benchmark-halo-protocol.md',
    'theory224-halo-registry.json', 'theory227-halo-registry.json',
    'theory416-scoped-math-publication-v1.json',
    'atlas-deltas/theory416/grammar-manifest.json',
    'atlas-deltas/theory416/grammar.jsonl',
    'atlas-deltas/theory416/atlas/manifest.json',
    'atlas-deltas/theory416/reviewed-records-v1.json',
    'campaign-code/theory416/halo-blind/advisory-v1.json',
    'campaign-code/theory416/geometry/moment-End-DGA-output-v1.json',
    'campaign-code/theory416/integral/projective-compression-v1.json',
    'campaign-code/theory416/integral/as3-mod9-lift-v1.json',
] + ['benchmark-clients/'+c+'-v31.json' for c in CLIENTS]
pins = [pin(p) for p in core_paths]
by_path = {p['path']:p for p in pins}
specs = {c:json.loads((ROOT/('benchmark-clients/'+c+'-v31.json')).read_text()) for c in CLIENTS}
records = json.loads((ROOT/'atlas-deltas/theory416/reviewed-records-v1.json').read_text())['records']
by_id = {r['id']:r for r in records}
grammar = [json.loads(l)['payload'] for l in (ROOT/'atlas-deltas/theory416/grammar.jsonl').read_text().splitlines()]
gate_sorts = {g['expected_type'] for s in specs.values() for g in s['hard_obligations']}
native = [r for r in grammar if r.get('declaration_kind') in ('native-rule','native-interface')]
assert len(grammar)==92 and len(native)==3
new_native_gate_matches = [r['id'] for r in native if r.get('output_sort') in gate_sorts]
assert new_native_gate_matches == []

# These checks test the actual consumer shortcut, not a full replay of old proofs.
rh = Q(144)*(-2+sum((1-Q(1,e) for e in [3,2,3,6]),Q(0)))
assert rh == 96 and 1+rh/2 == 49 and 174-114 == 60
A = [[1,0],[0,-1]]
B = [[0,0],[1,0]]
assert trace(A)==0 and trace(B)==0 and trace(matmul(A,A))==2
commutator_checks = []
for g in [1,2,3]:
    T=[[1,g],[0,1]]; Ti=[[1,-g],[0,1]]
    At = matmul(matmul(T,A),Ti)
    ab=matmul(A,B); bat=matmul(B,At)
    comm=[[ab[i][j]-bat[i][j] for j in range(2)] for i in range(2)]
    assert trace(comm)==2*g
    commutator_checks.append({'g':g,'transported_graded_commutator_trace':trace(comm)})
compression = json.loads((ROOT/'campaign-code/theory416/integral/projective-compression-v1.json').read_text())
D = [list(map(Q,r)) for r in compression['unitarity_loss_gram']]
assert D == [list(c) for c in zip(*D)] and matmul(D,D)==D and rank(D)==3
assert (7-trace(D))/7==Q(4,7)
lift=json.loads((ROOT/'campaign-code/theory416/integral/as3-mod9-lift-v1.json').read_text())
assert lift['B_corrected_y_mod9']=='y+1'
assert 3%9 != 0
checks = {
    'schema':'Theory417BlindCheapMathematicalControls-v1', 'baseline_commit':BASE,
    'automatic_promotions':0, 'root_adjudicated':False,
    'authority':'advisory exact arithmetic on published baseline inputs; no new source theorem or global proof',
    'reason_for_checks':'The displayed guards are necessary inputs to this new four-client sentinel; no full historical campaign was replayed.',
    'classical-hodge':{'full_relation_rank':174,'constructed_relation_rank':114,'residual_rank':60,
        'conditional_Riemann_Hurwitz':{'cover_degree':144,'inertia_orders':[3,2,3,6],'two_g_minus_two':str(rh),'genus':49},
        'limit':'Arithmetic consistency only; published geometric support, saturation and covering hypotheses are retained inputs. NS marking is not full H2 transport.'},
    'categorical-kahler':{'A':A,'B':B,'trace_A_squared':2,'transported_commutator_checks':commutator_checks,
        'limit':'The trace homotopy fiber needs its own operations; ordinary matrix commutator closure cannot be substituted for transported cellular closure.'},
    'discrete-lie':{'loss_gram_symmetric':True,'loss_gram_idempotent':True,'loss_rank':3,'normalized_trace_compression_gram':'4/7',
        'limit':'Exact defect of the retained depth1 compression, not nonexistence of any global action or another coefficient receiver.'},
    'condensed-perfectoid':{'corrected_y':'y+1','third_iterate_minus_y_mod9':3,'order_three_rejected':True,
        'limit':'This affine lift is not order three; no assertion that every possible integral lift is obstructed.'},
    'grammar_delta':{'rows':len(grammar),'native_rules':2,'native_interfaces':1,
        'native_output_sorts':sorted({r['output_sort'] for r in native}),
        'exact_broad_gate_output_matches':new_native_gate_matches,
        'limit':'Only Theory416 delta declarations inspected; no exhaustive cumulative route search and no inference of global absence.'},
    'status':'PASS'
}
checks_pin=dump('cheap-mathematical-controls-v1.json',checks)

# The initial broad historical query touched baseline root files. Record this
# exposure explicitly instead of claiming an unrealistically narrow read set.
query_args=['rg','-l','classical-hodge|categorical-kahler|condensed-perfectoid|discrete-lie',
    'campaign-code/theory416/root','--glob','*.json','--glob','!input*','--glob','!source*',
    '--glob','!continuity*','--glob','!publication*','--glob','!campaign*','--glob','!scope*','--glob','!*-ledger*']
touched=subprocess.check_output(query_args,cwd=ROOT,text=True).splitlines()
collateral=[pin(p) for p in touched]
ledger={
    'schema':'Theory417BlindReadLedger-v1','baseline_commit':BASE,'created_utc':STAMP,
    'corpus_reads':0,'web_calls':0,'new_source_bodies_read':0,
    'content_inputs':pins,
    'content_read_scope':{
        'protocols':'Complete AGENTS.md and benchmark-halo-protocol.md.',
        'specs':'All four v31 files parsed; hard obligations, type guards, hostile controls, search bounds and version metadata displayed.',
        'records':'Published Theory416 89-row file parsed; titles enumerated and statement/remaining-operand/guard projections displayed. Long first projection was truncated. Selected rows were then read separately.',
        'prior_blind':'Theory416 prior blind advisory read, including existing benchmark conclusions and historical source references. This is permitted baseline evidence, not a claim to be blind to Theory416.',
        'math_inputs':'Three small published receipts read; cheap receiver-level arithmetic computed from their exact data.',
        'atlas':'Manifest keys and manifest digests pinned; global atlas was not traversed.',
        'grammar':'Theory416 manifest read and full 92-row delta parsed; final three native declarations displayed and all output sorts tested.'},
    'filename_only_discovery':[
        'Initial rg --files for theory416/benchmark/atlas/grammar/client names, excluding next-campaign, planning/after-theory416 and theory417.',
        'Targeted rg --files for theory416, benchmark-client, registry and manifest names; filename output was large and truncated.',
        'rg --files campaign-code/theory416 atlas-deltas/theory416; filename output was large and truncated.',
        'Directory-name enumeration for Theory416 halo locations and version-name enumeration for benchmark clients.'
    ],
    'historical_root_text_query':{
        'argv':query_args,
        'read_mode':'Earlier rg -n returned only client-name matching lines, with truncated output. No complete root file was opened by that query. The final ledger -l pass records all matching file pins without reading their bodies into model context.',
        'pins':collateral,
        'honesty_qualification':'The matching lines included IDs in the predecessor execution scope and operative-successor-view, plus Theory416 published baseline boundary summaries in record assembly. No successor recommendation, Theory417 scope, priorities, expected result, or new source body was inspected. This collateral historical metadata is disclosed, not hidden.'},
    'prohibited_inputs_unread':['next-campaign-after-theory416*','planning/after-theory416/**','Theory417 expected conclusions','other Theory417 agent packets','../poly-assist/**','new source bodies'],
    'blindness':'Fresh to Theory417 source suggestions and expected conclusions; conditioned only on immutable published predecessor evidence and the four standing specifications. Not blind to existing Theory416 results.',
    'boundedness':'No full backend search, no native checker calls, no deep benchmark attacks, no promotions or root authority writes.'
}
ledger_pin=dump('read-ledger-v1.json',ledger)

data={
'classical-hodge':{
 'record_ids':['t416-root-marking-88','t416-root-marking-89'],
 'hypotheses':['A receiver-labelled cycle/period comparison must preserve the original relative18/special84/integral134 markings and the transcendental rank4 component.','Principal reconstruction requires an actual supported divisor relation in the constructed module.'],
 'changed_inputs':'Theory416 constructs the saturated rank114 relation module on the retained132 divisors and certifies full NS18 monodromy image144 with genus49 marking cover. These supersede the former rank90 and missing-complement baseline subclauses.',
 'trigger':'An actual remaining full192 relation direction with a supported rational function, or a coefficient-correct same-object filtered comparison carrying the specified transcendental and marking data.',
 'falsifier':'174-114=60 leaves full-catalog directions outside complete132. Trivializing NS18 does not trivialize the independent rank4 transcendental system; checking only divisor transport cannot establish the filtered H2 square.',
 'residuals':['Remaining60 full192 relations; original312 Chow products and composition.','Effective reconstruction bounds and family/function descent.','Genus49 cover equations/compactification and exact original marking/cochain/deRham/transcendental comparisons.'],
 'guard_additions':['Index2 section obstruction applies to the fourteen constructed genus-one fibrations only.','No arbitrary rational Hodge class-to-ideal constructor follows from a principal relation constructor.'],
 'conclusion':'Scoped algebraic reconstruction and NS-marking inputs strengthened in the predecessor; the three broad standing gates remain open under this blind inspection.'},
'categorical-kahler':{
 'record_ids':['t416-geometry-20','t416-geometry-33'],
 'hypotheses':['A trace homotopy fiber needs coherent operations compatible with transported multiplication on the actual unipotent-circle local system.','A same-W local resolution must be glued and compared to original categorical or physical insertion maps.'],
 'changed_inputs':'Theory416 supplies the integral transported End cellular DGA and explicit same-W ramification Ext modules; the trace failure is an exact additional guard.',
 'trigger':'A constructed trace homotopy fiber with checked higher coherences, or original-receiver off-diagonal/physical insertion maps with the required naturality square.',
 'falsifier':'For A=diag(1,-1), A squared has trace2. For degree0 A and degree1 B=E21 under T=[[1,g],[0,1]], trace(A B - B Ad(T)A)=2g. Naive trace-zero closure fails even though ordinary matrix commutators are traceless.',
 'residuals':['Trace homotopy fiber multiplication and higher coherences.','Global gluing, cross-summands, boundary stalks, d2, Atiyah and reduced semiregularity.','Original Floer/A-infinity/quilt/brane/Novikov and six physical insertion maps.'],
 'guard_additions':['Half-trace splitting cannot be used integrally at2.','Local Ext and transported End multiplication are distinct from the original global categorical response receiver.'],
 'conclusion':'The predecessor supplies local algebra and a sharper obstruction; no native categorical arrow or nonlinear naturality square is established.'},
'discrete-lie':{
 'record_ids':['t416-integral-history-58','t416-integral-history-67'],
 'hypotheses':['An action-compatible comparison must preserve the actual noncompact action, original building coefficients and named state/clock.','Finite compression must be distinguished from an invariant representation on its retained range.'],
 'changed_inputs':'Theory416 gives an actual28-by7 isometric boundary image and its retained7-dimensional compression with exact rank3 loss; compact shear remains unitary.',
 'trigger':'An original-receiver equivariant chain map preserving incidence, induced coefficients, overlaps and action, or a new invariant comparison with the full source action and state/clock.',
 'falsifier':'The exact loss Gram is a nonzero symmetric idempotent of rank3. Hence G*G differs from I and normalized trace(G*G)=4/7; the retained finite compression cannot serve as the unitary full-group action.',
 'residuals':['Original depth6 building markings and coefficient-correct equivariant chain maps.','Actual orbit/counting comparison and named M6/M81 PF-state/physical-clock transport.','Measurable boundary, apartment overlap and global rigidity hypotheses.'],
 'guard_additions':['Changing the state, adding a correction channel, or enlarging a matrix corner requires a new receiver comparison.','Compression obstruction is scoped to the named finite range; it is not a universal no-go for diffuse actions.'],
 'conclusion':'The exact compression obstruction sharpens a tempting false adapter; no broad action/globalization gate is discharged.'},
'condensed-perfectoid':{
 'record_ids':['t416-integral-history-42','t416-integral-history-48'],
 'hypotheses':['Finite additive Witt F,V,R data at lengths1-4 must be extended to the actual polynomial, filtered and derived/solid receiver before any limit exchange conclusion.','A global integral deck action requires the correct order and gluing, not only an affine equation-preserving lift.'],
 'changed_inputs':'Theory416 supplies actual mod3 AS3 deRham/cup/F,V data and a finite nine-component F,V,R source mapping to a declared27-weight target envelope. The scoped cokernel is C3^27 at each level, not the full derived comparison cone.',
 'trigger':'A coefficient/topology-correct original-tower comparison with explicit derived/solid specialization and effective descent, or the missing global integral crystalline/Witt comparison maps.',
 'falsifier':'The published affine correction has B9(y)=y+1, so B9 cubed(y)-y=3 mod9, nonzero. It cannot be promoted to an order3 deck lift. Four finite additive levels also omit polynomial multiplication, base dt and inverse-limit data.',
 'residuals':['Global integral AS3 basis, F,V, infinity gluing, order3 deck lifts and quotient pull-push.','Polynomial multiplication, base dt, full comparison cone and negative cotangent maps.','Filtered PD/Nygaard, original geometric specialization, solid inverse limits and perfectoid descent.'],
 'guard_additions':['Rank6,a2 AS3 cannot fill the distinct rank4,a1 A5 receiver.','Finite selected-envelope cokernel is not a derived PD/solid cone; constant-coefficient additive structure is not the full Witt complex.'],
 'conclusion':'Finite comparison operands have strengthened, while all four condensed/perfectoid hard gates retain their original topology, coefficient and realization debt.'}
}
clients=[]
for c in CLIENTS:
    x=data[c]; s=specs[c]
    clients.append({
        'client_id':c,'spec_version':s['spec_version'],'baseline_spec':by_path['benchmark-clients/'+c+'-v31.json'],
        'hypotheses':x['hypotheses'],'exact_changed_inputs':{'source_campaign':416,'new_Theory417_inputs':[],'statement':x['changed_inputs'],'record_ids':x['record_ids']},
        'trigger':x['trigger'],'trigger_status':'conditional reopening test; no Theory417 frontier visible',
        'cheapest_falsifier_or_missing_producer':x['falsifier'],'residuals':x['residuals'],
        'guards':{'standing_type_guards':s['type_guards'],'additional_receiver_guards':x['guard_additions']},
        'provenance':{'record_file':by_path['atlas-deltas/theory416/reviewed-records-v1.json'],'records':[
            {'id':r,'authority_class':by_id[r]['authority_class'],'native_composable':by_id[r]['native_composable'],'record_sha256':digest(json.dumps(by_id[r],sort_keys=True,separators=(',',':')).encode())} for r in x['record_ids']],
            'cheap_controls':checks_pin},
        'hard_obligations':[{'id':g['id'],'expected_type':g['expected_type'],'status':'unchanged-open'} for g in s['hard_obligations']],
        'bounded_conclusion':x['conclusion'],'authority':'advisory sentinel; original producer authority retained',
        'deep_attack_started':False,'automatic_promotions':0,'root_adjudicated':False
    })
packet={
    'schema':'Theory417SealedBlindAdvisory-v1','campaign':417,'baseline_commit':BASE,'created_utc':STAMP,
    'role':'fresh blind benchmark sentinel','status':'frozen-advisory','corpus_reads':0,'source_bodies_read':0,
    'automatic_promotions':0,'root_adjudicated':False,'root_is_sole_authority':True,
    'blind_ledger':[ledger_pin], 'input_pins':pins,
    'atlas_semantic_digest':json.loads((ROOT/'atlas-deltas/theory416/atlas/manifest.json').read_text())['target_semantic_digest'],
    'grammar_target_digest':json.loads((ROOT/'atlas-deltas/theory416/grammar-manifest.json').read_text())['target_digest'],
    'scope':'All four standing clients; published Theory416 delta, standing v31 specs and explicit cheap receiver controls. No Theory417 expected conclusions or new source conditioning.',
    'search_bounds':{'published_delta_records':89,'grammar_delta_rows':92,'client_specs':4,'hard_gates':15,'native_checker_calls':0,'corpus_reads':0,'deep_attacks':0,'full_backend_search':False},
    'standing_clients':clients, 'cheap_mathematical_controls':checks_pin,
    'blindness':ledger['blindness'],'collateral_read_qualification':ledger['historical_root_text_query']['honesty_qualification'],
    'new_native_output_sorts':checks['grammar_delta']['native_output_sorts'],
    'new_native_broad_gate_matches':[],
    'non_claims':['No new theorem or formal proof.','No broad benchmark discharge or automatic promotion.','No exhaustive no-path result.','No inference that an undeclared future adapter is impossible.','No interpretation of old benchmark retrieval as new Theory417 evidence.'],
    'overall_conclusion':'All four clients received a cheap mathematical sentinel. Scoped predecessor producers and exact guard changes are recorded; all15 broad gates remain open within this bounded inspection.',
    'handoff':'Compare only a later explicitly typed frontier delta to these frozen receiver predicates. This packet chooses no campaign outcome or research priority.'
}
assert len({c['client_id'] for c in clients})==4
assert sum(len(c['hard_obligations']) for c in clients)==15
packet_pin=dump('advisory-v1.json',packet)
validation={'schema':'Theory417BlindShapeAndPinCheck-v1','status':'PASS','baseline_commit':BASE,'four_unique_clients':True,
    'hard_gate_count':15,'automatic_promotions':0,'root_adjudicated':False,'corpus_reads':0,'nonempty_blind_ledger':True,
    'all_core_and_collateral_pins_equal_baseline':True,'cheap_checks':'PASS','packet':packet_pin}
validation_pin=dump('validation-v1.json',validation)
script=pathlib.Path(__file__)
seal={'schema':'Theory417BlindSeal-v1','baseline_commit':BASE,'sealed_utc':STAMP,'status':'SEALED',
    'automatic_promotions':0,'root_adjudicated':False,'corpus_reads':0,
    'artifacts':[packet_pin,ledger_pin,checks_pin,validation_pin,{'path':str(script.relative_to(ROOT)),'bytes':script.stat().st_size,'sha256':digest(script.read_bytes())}],
    'immutability':'Append a new version if correction is required; do not rewrite this evidence.'}
seal_pin=dump('seal-v1.json',seal)
print(json.dumps({'packet':packet_pin,'seal':seal_pin,'validation':'PASS','standing_clients':CLIENTS}))
