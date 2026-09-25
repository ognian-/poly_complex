"""Prepared append-only Theory263 publication; main review/execution required.

No work/bulk ledgers or historical artifacts are created by this publisher.
Parent pointers are the corrected current Theory262 v2 pointers, not v1.
Generic grammar rows are declarations; executable native APIs remain manual.
"""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import json

from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory262_live_search import CURRENT as PARENT_CURRENT
from theory263_live_search import CURRENT as NEW_CURRENT
from theory263_search import RULES


PARENT = deepcopy(PARENT_CURRENT)
CURRENT = deepcopy(NEW_CURRENT)
COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
PARENT_LINKS = (
    ('t262-completed-roos','filtered-roos-transport'),
    ('t262-backward-comparison','prescribed-comparison'),
    ('t262-collision-boundary','hodge-bridge'),
    ('t262-lean-transport','resolvent-kernel'),
)
MAIN = 'theory263-main-mathematics.md'
LEAF_MAIN = 'theory263-leaf-information-adjudication.md'
CORPUS = 'theory263-corpus-review.json'
SUPPLEMENT = 'theory263-corpus-integration.json'
COVERAGE = 'adjudication/theory263/coverage-v1.json'
MIRROR_CARDS = '../poly-assist/backlog/arxiv-candidates.jsonl'
GUARDS = [
    'automatic_promotions=0; main receiver-local adjudication is the promotion boundary',
    'source roles, card contact and equal scalar values do not create constructor operands',
    'retain coefficient, carrier, variance, degree, filtration, orientation, topology and branch',
    'bounded search interruption is not nonexistence; comparison is not equivalence',
    'generic grammar declaration is not executable; native API requires actual named inputs',
    'formal-series, analytic, condensed, solid and perfectoid receivers remain distinct',
]
PHASES = (
    ('baseline', 38531, 38534, 'Baseline, blind halo, source pins and frozen bulk frame',
     ['theory263-baseline.json', 'theory263-blind-halo.md', 'theory263-bulk-preparation.md']),
    ('transport', 38535, 38544, 'Two-order filtered/Roos transport, topology and bond homotopies',
     ['theory263-transport.md', 'theory263-transport.json']),
    ('comparisons', 38545, 38550, 'Prescribed categorical comparison and internal-Hom constraints',
     ['theory263-comparison.md', 'theory263-comparison.json', 'theory263-independent-review.md']),
    ('corpus-native', 38551, 38560, 'Source challenges, ramified Hodge prerequisite and orthogonal receivers',
     ['theory263-corpus-review.md', 'theory263-corpus-integration.md',
      'theory263-hodge-bridge.md', 'theory263-metric.md', 'theory263-leaf-trees.md',
      'theory263-leaf-information.md']),
    ('bulk', 38561, 38568, 'Source-role family interpretation, exceptions and disjoint operational merge',
     ['theory263-bulk-preparation.md', COVERAGE]),
    ('search-policy', 38569, 38574, 'Independent instances, main adjudication, feedback and recurrent lanes',
     ['theory263-search-adjudication.json', 'theory263-source-search-review.md',
      'theory263-policy.md', 'theory263-conditioned-halo.md']),
    ('publication', 38575, 38578, 'Selective formal kernel, publication, validation and synthesis',
     ['env-lean/EnvLean/Resolvent263.lean', MAIN, 'theory263-publication-plan.md']),
)


def load(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT / path)}


def insist(condition, message):
    if not condition:
        raise ValueError(message)


def specs():
    """Exactly the four real input/result ports of the reviewed native wrapper."""
    data = {
        'prescribed-comparison': {
            'title': 'Finite natural comparisons with prescribed incoming and outgoing legs',
            'argument': 'theory263-comparison.md', 'receipt': 'theory263-comparison.json',
            'module': 'apoly/theory263_comparison.py', 'callable': 'construct',
            'guards': ['finite Set profunctors with checked actions and natural named legs',
                       'actual coend classes; full naturality beyond pointwise allowed values',
                       'bijectivity checked on the original comparison, not its transpose',
                       'function-table cap includes residual construction; excludes CPU/coend costs'],
            'debt': 'No derived/geometric equivalence, absent intended legs, or arbitrary source-card binding.'},
        'metric-fold': {
            'title': 'Maximal nonexpanding metric quotient with graded observers and retained residual',
            'argument': 'theory263-metric.md', 'receipt': 'theory263-metric.json',
            'module': 'apoly/theory263_metric.py', 'callable': 'construct',
            'guards': ['finite positive rational metric and explicit surjective partition',
                       'shortest-path closure, not raw inter-fibre minima alone',
                       'finite real-valued observers with explicit Lipschitz grade',
                       'retain original-pair residual; no full tropical-curve spectrum inference'],
            'debt': 'No full tropical rational-function semifield, congruence spectrum, or geometric-prime receiver.'},
        'leaf-tree': {
            'title': 'Leaf-conditioned complete-graph tree polynomial and direct-sum basis blocks',
            'argument': 'theory263-leaf-trees.md', 'receipt': 'theory263-leaf-trees.json',
            'module': 'apoly/theory263_leaf_trees.py', 'callable': 'construct',
            'guards': ['n>=2, proper prescribed leaf set and undirected exact weights',
                       'complete labelled graph; edges within prescribed leaves are loops in the basis matroid',
                       'signed scalar cancellation does not remove combinatorial bases',
                       'no signed Pluecker coefficients, arbitrary hypergraph circuits or full tropical flag variety'],
            'debt': 'General hypergraph orientation, valuated circuits and full degenerate flag realization remain unsupplied.'},
        'filtered-roos-transport': {
            'title': 'Strict normalized filtered/Roos interchange and supplied bond-homotopy comparison',
            'argument': 'theory263-transport.md', 'receipt': 'theory263-transport.json',
            'module': 'apoly/theory263_transport.py', 'callable': 'transport',
            'guards': ['normalized supplied SDR with possibly nonzero base target differential',
                       'exact all-degree polynomial square, chain and supplied-homotopy guards before finite truncation',
                       'uniform positive t-gain for stage perturbation and changed bond',
                       'two-column nilpotence is separate from t-adic convergence',
                       'actual uniform-t-adic countable product; bounded stationary polynomial executor',
                       'inclusion bond-homotopy square retains KSI and is not generally strict'],
            'debt': 'No ordinary-limit equivalence, arbitrary topology, native solid/perfectoid realization, or unsupplied higher coherence.'},
    }
    insist(set(data) == {r.name for r in RULES}, 'native rule inventory changed; main review required')
    result = []
    for rule in RULES:
        d = data[rule.name]
        result.append({**d, 'slug': rule.name, 'inputs': list(rule.inputs), 'output': rule.output,
            'authority': 'main-adjudicated receiver-local proof with bounded exact supplied-input checks',
            'api': {'path': d['module'], 'entrypoint': d['callable'],
                    'argument': 'one exact structured input packet; not an atlas record ID',
                    'search_wrapper': 'apoly/theory263_search.py', 'interface': rule.name,
                    'input_sorts': list(rule.inputs), 'output_sort': rule.output,
                    'requires': 'named raw registry occurrence, independently requested goal, manual reviewer and evidence'}})
    return result


def read_cards():
    """Freeze all24 original cards, but never promote their scout status."""
    original_dispositions = {r['card_id']: r['disposition'] for r in load(CORPUS)['card_dispositions']}
    dispositions = {r['card_id']: r['disposition'] for r in load(SUPPLEMENT)['cards']}
    expected = {f'W35-C{i:03d}' for i in list(range(1,15)) + list(range(101,111))}
    insist(set(dispositions) == set(original_dispositions) == expected,
            'exactly24 reviewed card addresses required in both append-only source reviews')
    result = []
    for line_number, raw in enumerate((ROOT / MIRROR_CARDS).read_bytes().splitlines(keepends=True), 1):
        row = json.loads(raw)
        cid = row.get('candidate_id')
        if cid not in expected:
            continue
        result.append({'card_id': cid, 'paper': row['paper'], 'scout_record': row,
            'scout_status_is_not_authority': True, 'review_disposition': dispositions[cid],
            'original_reader_disposition': original_dispositions[cid],
            'source_occurrence': {'path': MIRROR_CARDS, 'line': line_number,
                                  'raw_line_sha256': sha256(raw).hexdigest()},
            'adjudication': [pin(MAIN), pin(CORPUS), pin(SUPPLEMENT)]})
    insist(len(result) == 24 and {r['card_id'] for r in result} == expected,
            'missing or duplicated Wave35 card occurrence')
    return sorted(result, key=lambda r: r['card_id'])


def card_contract(card):
    """Corrected contacts are explicit; raw scout assertions remain quarantined."""
    cid = card['card_id']
    contacts = {
        'W35-C003': ('source-fixed-pole', 'source-scoped-smooth-theorem-and-native-scope-challenge',
            'Proper smooth fixed-pole family only; arbitrary derived/bundle base change and smooth connection base change are distinct. '
            'No degeneration across the collision, no Yu/potential/regulator input, and no solid-category realization.'),
        'W35-C005': ('source-deck-presentation', 'source-scoped-quotient-plus-independent-index-two-control',
            'Retain two-sided weakly special square-complex hypotheses, labelled factorizations and stabilizers. '
            'Subdivision removes inversions; simplicity is extra. A finite metric chart is not this square-complex receiver.'),
        'W35-C007': ('source-braid-factor', 'exact-scalar-corollary-falsifier-with-downstream-proof-quarantine',
            'The B3 determinant1+t+t^2 refutes the advertised scalar support corollary. Preserve t-dependent coefficients in the valid '
            'determinant identity. Withhold the two dependent example proofs and fixed-diagram necessity; do not declare their conclusions false.'),
        'W35-C104': ('source-localization-gap', 'naturality-proof-gap-plus-corrected-classifying-space-control',
            'The displayed fractured-section map is not natural on the open complement. Gluing conclusion remains unverified, not refuted. '
            'The valid Gm/BGm obstruction uses Pic(P1_k)=Z and Pic(k)=0; it supplies no solid/perfectoid gluing theorem.'),
        'W35-C101': ('metric-fold', 'source-inspired-native-metric-receiver-not-source-theorem-instantiation',
            'Native finite metric recovery uses an explicit Lipschitz grade. The source full rational-function semifield, integral slopes, '
            'geometric primes and parallel-ray data are not replaced by finite evaluation; unfiltered T^V cannot determine metric.'),
        'W35-C107': ('leaf-tree', 'checked-leaf-specialization-not-full-source-realization',
            'Retain the source generic-hyperplane/nonvanishing guard and complement edge-label convention. The native positive basis polynomial '
            'does not supply signed hypergraph Pluecker sums, all tropical flags or a Hodge cycle.'),
        'W35-C004': ('corpus', 'explicitly-deferred-native-adapter',
            'Optional source deep read deferred; Bernstein-Sato D-module data is not an affine-Hecke Bernstein name match. No native annihilator receiver.'),
        'W35-C014': ('corpus', 'retained-scout-lexical-screen-control',
            'Contact/flat structure are not t-structure, numeric-fold is not ETP fold, and knot K_2 is not motivic K2. '
            'No mirror rerun or corrected blind-spot success is inferred from this contact record.'),
    }
    target, role, blocker = contacts.get(cid, ('corpus', 'scout-level-contact-only',
        'No native theorem or adapter is inferred; retain the source guards, missing adapters, scout disposition and reopening conditions.'))
    return {'target': 't263-' + target, 'role': role, 'blocker': blocker,
            'native_promotion': False, 'original_card_preserved': True}


def coordinate_specs():
    """Eight typed quantities extracted from pinned native/source-control receipts."""
    tr = load('theory263-transport.json')['fixture']['input']
    ranks = [[degrees.count(k) for k in (0,1,2)] for degrees in (tr['degrees'], tr['H_degrees'])]
    metric = load('theory263-metric.json')
    m = metric['native']
    leaf = load('theory263-leaf-trees.json')['example']
    hodge = load('theory263-hodge-bridge.json')
    contracts = {r['id']:r for r in load(CORPUS)['contracts']}
    deck = contracts['T263-SOURCE-DECK-PRESENTATION']['native_control']
    braid = contracts['T263-SOURCE-BRAID-FACTOR-FALSIFIER']
    insist(ranks==[[2,4,2],[1,2,1]], 'labelled transport rank fixture changed')
    insist(Fraction(m['metric'][0][3])==Fraction(m['quotient_metric'][0][2])+Fraction(m['residual'][0][3]),
            'metric coordinate residual identity failed')
    insist(int(leaf['core_tree_value'])*int(leaf['attachment_sums'][0])*int(leaf['attachment_sums'][1])
            ==int(leaf['factorized_value']), 'leaf coordinate factorization failed')
    insist(hodge['components']==['M','T','B_plus','B_minus'], 'refined component labels changed')
    insist('det(I-t^-3 U^2)=1+t+t^2' in braid['checked'], 'B3 determinant receipt changed')
    return [
      {'slug':'stage-target-ranks', 'carrier':'stationary eight-basis C and four-basis H in the frozen transport fixture',
       'coefficient':'Q[[t]]', 'kind':'FreeModuleRanksByCochainDegree', 'values':ranks, 'shape':[2,3],
       'axes':[{'name':'complex','labels':['C','H']},{'name':'cochain_degree','labels':[0,1,2]}],
       'normalization':'ranks over Q[[t]], not Q dimensions; modulo t^A restriction of scalars multiplies by A',
       'guards':['these numbers do not count cohomology groups','t-adic filtration order is not cochain degree'],
       'receipt':'theory263-transport.json','extractor':'fixture.input.degrees and H_degrees',
       'argument':'theory263-transport.md','target':'filtered-roos-transport'},
      {'slug':'metric-shortcut', 'carrier':'four labelled line points(0,1,9,10), partition[0,1,1,2], outer pair(0,3)',
       'coefficient':'Q', 'kind':'OriginalQuotientResidualDistance',
       'values':[int(m['metric'][0][3]),int(m['quotient_metric'][0][2]),int(m['residual'][0][3])], 'shape':[3],
       'axes':[{'name':'distance_quantity','labels':['original','quotient_shortest_path','retained_loss']}],
       'normalization':'same original outer pair and its named quotient images; original=quotient+residual',
       'guards':['maximal nonexpanding finite quotient, not isometry','all distance units use the supplied rational line metric'],
       'receipt':'theory263-metric.json','extractor':'native.metric[0][3], quotient_metric[0][2], residual[0][3]',
       'argument':'theory263-metric.md','target':'metric-fold'},
      {'slug':'observer-grades', 'carrier':'labelled two-point observer(0,3/2), evaluated at distances1 and2',
       'coefficient':'Q', 'kind':'ExactRationalLipschitzGrades', 'values':metric['two_point_separator']['Lipschitz_grades'],
       'shape':[2], 'axes':[{'name':'metric_distance','labels':[1,2]}],
       'normalization':'absolute observer difference divided by the named positive distance',
       'guards':['finite real-valued observer','same unfiltered function algebra does not identify its Lipschitz grade'],
       'receipt':'theory263-metric.json','extractor':'two_point_separator.Lipschitz_grades',
       'argument':'theory263-metric.md','target':'metric-fold'},
      {'slug':'leaf-factor-evaluation', 'carrier':'K5 labelled0..4, prescribed leaves{0,1}, weights w_ij=(i+1)(j+1)',
       'coefficient':'Z', 'kind':'LeafPolynomialEvaluationAndBasisCount',
       'values':[int(leaf['core_tree_value']),*[int(v) for v in leaf['attachment_sums']],
                 int(leaf['factorized_value']),leaf['uniform_basis_count']], 'shape':[5],
       'axes':[{'name':'labelled_quantity','labels':['core_tree_sum','leaf0_attachment_sum',
               'leaf1_attachment_sum','weighted_tree_sum','combinatorial_basis_count']}],
       'normalization':'integer specialization of the labelled basis polynomial; final coordinate is a count, not a weighted sum',
       'guards':['proper prescribed leaf set','signed specialization may vanish without changing basis count'],
       'receipt':'theory263-leaf-trees.json','extractor':'example core, attachment, factorized and uniform-count fields',
       'argument':'theory263-leaf-trees.md','target':'leaf-tree'},
      {'slug':'refined-component-genera', 'carrier':'quadratically refined T249/T262 quotient central fibre at t=2',
       'coefficient':'Z (genus invariants); geometric base C and Chow coefficients Q',
       'kind':'LabelledNormalizationComponentGenera', 'values':hodge['component_genera'], 'shape':[4],
       'axes':[{'name':'normalization_component','labels':hodge['components']}],
       'normalization':'genera of M,T,B_plus,B_minus, not product dimensions or graph Betti numbers',
       'guards':['quadratic base change r=R^2 and retained node/branch labels','rational bridges remain before Chow equivalence'],
       'receipt':'theory263-hodge-bridge.json','extractor':'components and component_genera',
       'argument':'theory263-hodge-bridge.md','target':'hodge-bridge'},
      {'slug':'ramified-unit-valuations', 'carrier':'same refined model, chosen branch at t=2 with t+2 invertible',
       'coefficient':'Z (divisorial valuations); geometric base C and Chow coefficients Q',
       'kind':'UniformizerNormalizedComponentValuations', 'values':[1,2,8], 'shape':[3],
       'axes':[{'name':'specified_function','labels':['R','r=R^2','t-2']}],
       'normalization':'ord(R)=1 on each central component; R^8=1-t^2/4',
       'guards':['opposite factor t+2 invertible','pullback unit boundary is2 beta_tilde, not beta_tilde',
                 'no flat pullback asserted on reduced singular fibres'],
       'receipt':'theory263-hodge-bridge.json','extractor':'formulas.unit_valuation and old_unit_valuation',
       'argument':'theory263-hodge-bridge.md','target':'hodge-bridge'},
      {'slug':'deck-presentation-index', 'carrier':'diagonal torus(C6 x C6)/<(3,3)> and its labelled product presentation',
       'coefficient':'Z', 'kind':'PresentationCardinalitiesAndCoverDegree',
       'values':[deck['domain_vertices'],deck['quotient_vertices'],deck['degree']], 'shape':[3],
       'axes':[{'name':'labelled_quantity','labels':['presentation_vertices','quotient_vertices','degree']}],
       'normalization':'product lattice6Z x6Z has index2 in<(6,0),(3,3)>',
       'guards':['coordinate fibres embed although presentation is two-to-one','image, presentation and full stabilizer are distinct'],
       'receipt':CORPUS,'extractor':'T263-SOURCE-DECK-PRESENTATION.native_control',
       'argument':'theory263-corpus-review.md','target':'source-deck-presentation'},
      {'slug':'braid-determinant-support', 'carrier':'B3 beta=sigma1, reduced Burau matrices with U(t)=S1(t)D(t)',
       'coefficient':'Z[t,t^-1] (listed coefficients in Z)', 'kind':'LaurentPolynomialCoefficientsAtNamedExponents',
       'values':[1,1,1], 'shape':[3], 'axes':[{'name':'t_exponent','labels':[0,1,2]}],
       'normalization':'det(I-t^-3 U(t)^2)=1+t+t^2 in the stated Burau convention',
       'guards':['t-dependent determinant factors cannot be replaced by a fixed scalar f',
                 'support is not confined to3Z, even up to an overall monomial shift',
                 'this refutes the displayed scalar corollary, not all conclusions in the paper'],
       'receipt':CORPUS,'extractor':'T263-SOURCE-BRAID-FACTOR-FALSIFIER.checked; independent Burau test',
       'argument':'theory263-corpus-review.md','target':'source-braid-factor'},
    ]


def make_grammar(old):
    rows = []
    for s in specs():
        rows.append({'id':'P'+str(len(old)+len(rows)+1), 'name':'Theory263['+s['slug']+']',
            'arity':len(s['inputs']), 'input_sorts':s['inputs'], 'output_sort':s['output'],
            'guards':GUARDS+s['guards'], 'status':s['authority'], 'residual':s['debt'],
            'semantic_executable':False, 'executor':None, 'manual_native_api':s['api'],
            'evidence':s['argument'], 'adjudication':pin(MAIN), 'receipt':pin(s['receipt']),
            'source_card_is_operand':False, 'automatic_promotions':0})
    insist(len(rows)==4, 'four genuine grammar ports required')
    raw=''.join(canonical({'ordinal':len(old)+i,'payload':r})+'\n' for i,r in enumerate(rows)).encode()
    path='atlas-deltas/theory263/grammar.jsonl'
    manifest={'format_version':2, 'kind':'grammar-delta', 'parent_manifest':PARENT['grammar'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['grammar']), 'parent_length':len(old),
        'parent_target_digest':digest_value(old), 'delta_path':path, 'delta_sha256':sha256(raw).hexdigest(),
        'delta_length':len(rows), 'target_length':len(old)+len(rows), 'target_digest':digest_value(old+rows)}
    return rows,{path:raw,CURRENT['grammar']:json_data(manifest)}


def make_coordinates():
    rows=[]
    for s in coordinate_specs():
        typed={'carrier':s['carrier'],'coefficient':s['coefficient'],'coordinate_type':s['kind'],
               'values':s['values'],'axes':s['axes']}
        guards=GUARDS+s['guards']
        row={'schema':'Theory263Coordinate-v1','id':'coord-t263-'+s['slug'],**typed,
            'shape':s['shape'],'observer':s['kind'],'normalization':s['normalization'],
            'symmetry':[],'guards':guards,'authority':'main-adjudicated exact scoped native quantity','exact':True,
            'provenance':{**pin(s['receipt']),'source_sha256':file_sha(ROOT/s['receipt']),
                          'receipt':pin(s['receipt']),'argument':pin(s['argument']),
                          'adjudication':pin(MAIN),'extractor':s['extractor']},
            'native_target':'t263-'+s['target'],'automatic_promotions':0}
        row.update(raw_value_hash=digest_value(s['values']),shape_hash=digest_value(s['shape']),
            typed_value_hash=digest_value(typed),
            semantic_hash=digest_value({'typed':typed,'guards':guards,'authority':row['authority']}))
        rows.append(row)
    insist(len(rows)==8,'eight typed coordinate records required')
    prior=load(PARENT['coordinates']);path='theory263-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in rows).encode()
    manifest={'schema':'Theory263CoordinateDelta-v1','parent_manifest':pin(PARENT['coordinates']),
        'parent_delta':prior['jsonl'],'parent_delta_sha256':file_sha(ROOT/prior['jsonl']),
        'parent_count':prior['target_count'],'new_count':len(rows),
        'target_count':prior['target_count']+len(rows),'jsonl':path,'jsonl_sha256':sha256(raw).hexdigest(),
        'records':rows,'automatic_promotions':0,'main_adjudicated':True}
    manifest['digest']=digest_value(manifest)
    return rows,manifest,{path:raw,CURRENT['coordinates']:json_data(manifest)}


def prerequisites():
    """No closure receipt: closure may legitimately pin this publication."""
    paths={MAIN,LEAF_MAIN,CORPUS,SUPPLEMENT,'theory263-corpus-review.md','theory263-corpus-integration.md',
        'theory263-independent-review.md','theory263-independent-review.json',
        'theory263-native-objects.json','theory263-search-freeze.json','theory263-heldout-runs.json',
        'theory263-search-adjudication.json','theory263-policy-readiness.json',
        'theory263-source-search-runs.json',
        'theory263-policy.md','theory263-source-search-review.md','theory263-conditioned-halo.md',
        'theory263-conditioned-halo.json','theory263-hodge-bridge.md','theory263-hodge-bridge.json',
        'theory263-leaf-information.md','theory263-leaf-information.json',
        'halo-deltas/theory263/manifest.json',
        'env-lean/EnvLean/Resolvent263.lean','theory263-publication-plan.md',COVERAGE,CURRENT['registry'],MIRROR_CARDS}
    paths.update(PARENT.values())
    for s in specs(): paths.update((s['argument'],s['receipt'],s['module']))
    for _,lo,hi,_,evidence in PHASES:
        paths.update(evidence);paths.update(f'work-{n}.md' for n in range(lo,hi+1))
    missing=sorted(p for p in paths if not (ROOT/p).is_file())
    insist(not missing,'publication prerequisites missing: '+', '.join(missing))
    baseline=load('theory263-baseline.json')
    for name in ('atlas','grammar','coordinates'):
        insist(file_sha(ROOT/PARENT[name])==baseline['pins'][PARENT[name]],'corrected parent pin changed: '+name)
    parent_nodes=load(PARENT['atlas'])['deltas']['nodes']
    insist(file_sha(ROOT/parent_nodes['path'])==parent_nodes['file_sha256'],
            'corrected parent node delta digest changed')
    parent_ids={json.loads(line)['payload']['id'] for line in (ROOT/parent_nodes['path']).read_text().splitlines()}
    insist(all(old_id in parent_ids for old_id,_ in PARENT_LINKS),
            'named Theory262 successor endpoint missing from corrected parent node delta')
    for p in ('../poly-assist/wave-35-track3-near.md','../poly-assist/wave-35-track4-distant.md',
              '../poly-assist/wave-35-track5-assembly.md'):
        insist(file_sha(ROOT/p)==baseline['pins'][p],'pinned mirror scout report changed: '+p)
    frozen=load('theory263-search-freeze.json')
    insist(all(file_sha(ROOT/p)==h for p,h in frozen['pins'].items()),'frozen constructor bytes changed')
    coverage=load(COVERAGE)
    insist(coverage['disjoint'] and coverage['old_rows_preserved_byte_semantically'],
            'source-role registry lacks disjoint append-only verification')
    insist(coverage['combined_registry']['path']==CURRENT['registry'] and
            coverage['combined_registry']['sha256']==file_sha(ROOT/CURRENT['registry']),
            'current registry disagrees with reviewed coverage receipt')
    insist(coverage['mathematical_claims_verified']==0 and coverage['generic_bindings_added']==0,
            'bulk source-role coverage cannot promote mathematics or native bindings')
    return coverage


def prepare():
    """Prepare every output in memory; this function does not publish files."""
    coverage=prerequisites()
    old_grammar=reconstruct_grammar(PARENT['grammar'])
    grammar,outputs=make_grammar(old_grammar)
    coords,cm,coord_outputs=make_coordinates();outputs.update(coord_outputs)
    cards=read_cards();old=fast_materialize(PARENT['atlas']);new={c:[] for c in COLS}

    def node(slug,title,path,status,**extra):
        rid='t263-'+slug
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':'theory263',
            'carrier':path,'receiver':title,'status':status,
            'fiber':{'carrier':path,'receiver':title,'authority':status,
                     'coefficient':'explicit in receiver contract','domain':'named supplied objects or source-scoped contacts',
                     'grading':'address rank is not chain degree, filtration order or geometric dimension'},
            'automatic_promotions':0,**extra})
        return rid

    def edge(slug,source,target,kind,path,**extra):
        rid='t263-e-'+slug
        new['edges'].append({'id':rid,'source':source,'target':target,'kind':kind,
            'evidence':path,'guards':GUARDS,'automatic_promotions':0,**extra})
        return rid

    center=node('theory','Two-order construction, source challenges and retained typed residuals',MAIN,
                'main receiver-local mathematical synthesis')
    components=[(s['slug'],s['title'],s['argument'],s['authority'],s['debt']) for s in specs()]+[
        ('leaf-information','Positive-weight leaf-product Gibbs law and log-Hessian/Fisher adapter',
         'theory263-leaf-information.md','main-adjudicated conditional positive-weight native theorem',
         'Positive edge weights and normalized finite Gibbs measure required. No signed-measure Fisher or positive-definiteness claim without the stated gauge quotient; no frozen executable search port added.'),
        ('hodge-bridge','Ramified graph-boundary refinement and proper localization',
         'theory263-hodge-bridge.md','main-adjudicated native geometric prerequisite',
         'Plane-cover node maps, compatible octic resolution, proper/refined join comparison, fourfold nonvanishing and singular regulator remain missing.'),
        ('resolvent-kernel','Six noncommutative resolvent and square-zero inverse kernels',
         'env-lean/EnvLean/Resolvent263.lean','kernel-checked ring identities as recorded by main mathematics',
         'Not a formal proof of completeness, HPL, Chow geometry or native geometric comparison.'),
        ('corpus','Twenty-four separately scoped Wave35 contacts and corrected blockers',
         'theory263-corpus-integration.md','main source-scope adjudication plus separately proved native pilots',
         'Unexamined source claims and absent native adapters remain candidates, not theorem ports.'),
        ('source-fixed-pole','Fixed-pole smooth-family contract and degeneration mismatch',
         'theory263-corpus-review.md','inspected source-scoped theorem with retained dependencies',
         'No extension across present singular collision or native solid/perfectoid realization.'),
        ('source-deck-presentation','Labelled deck quotient and independently reconstructed index-two control',
         'theory263-corpus-review.md','source-scoped quotient; native finite example independently reconstructed',
         'No arbitrary metric-chart or building-globalization realization of the square-complex theorem.'),
        ('source-braid-factor','B3 scalar-factor counterexample and coefficient-ring correction',
         'theory263-corpus-review.md','independently reconstructed algebraic falsifier, main reviewed',
         'Topological lift and example conclusions require independent proofs; t-dependent factors must be retained.'),
        ('source-localization-gap','Fractured-section naturality failure and corrected Gm/BGm control',
         'theory263-corpus-review.md','independently reconstructed proof gap, not theorem negation',
         'The advertised gluing conclusion remains unverified; require a genuine natural map or another proof.'),
        ('independent-review','Independent native review and nontrivial categorical hostile',
         'theory263-independent-review.md','advisory review separately main adjudicated',''),
        ('search','Frozen named-input construction and scoped main search adjudication',
         'theory263-search-adjudication.json','bounded supplied-object evaluation, not whole-lineage holdout',
         'Known source/lineage exposure and correlated cases; no unrestricted discovery or CPU-speed claim.'),
        ('source-review','Bulk and literature source-memory exposure with interpretation residuals',
         'theory263-source-search-review.md','source-role/retrieval evaluation, not theorem proof',
         'A retrieved source role is not a constructed map or validated native operand.'),
        ('policy','Verifier-constrained trajectory policy evaluation',
         'theory263-policy.md','bounded evaluation and readiness assessment; no automatic proof authority',
         'No whole-lineage holdout or readiness for return-conditioned/reinforcement training is inferred.'),
        ('halo','Conditioned four-client benchmark receipts',
         'theory263-conditioned-halo.md','benchmark sentinels and scoped prerequisites',
         'Standing hard obligations remain unfilled unless explicitly discharged by their own receiver-local evidence.'),
    ]
    for slug,title,path,status,debt in components:
        extra={}
        match=next((s for s in specs() if s['slug']==slug),None)
        if match:
            extra={'ports':{'input_sorts':match['inputs'],'output_sort':match['output']},
                   'manual_native_api':match['api'],'semantic_executable':False,
                   'native_receipt':pin(match['receipt'])}
        elif slug=='leaf-information':
            extra={'native_receipt':pin('theory263-leaf-information.json'),
                   'semantic_executable':False,'manual_native_api':{
                       'path':'apoly/theory263_leaf_information.py','entrypoint':'construct',
                       'argument':'named packet with n, leaves, weights; positive rational complete-graph weights',
                       'requires':'manual receiver-local input verification; no frozen search rule'},
                   'search_rule_registered':False,
                   'guards':GUARDS+['strictly positive weights and finite normalized Gibbs law',
                       'log-Hessian/covariance statement retains its parameter and gauge conventions',
                       'signed or zero-weight specialization of a polynomial is not this probability receiver'],
                   'adjudication':pin(LEAF_MAIN)}
        rid=node(slug,title,path,status,**extra)
        edge(slug,rid,center,'adjudicated-component-of',path)
        new['proof_routes'].append({'id':'T263-ROUTE-'+slug,'role':'retained-full-argument-or-scoped-review',
            'carrier':path,'receiver':title,'status':status,'evidence':path,
            'main_adjudication':pin(LEAF_MAIN if slug=='leaf-information' else MAIN),'automatic_promotions':0})
        if debt:
            new['residual_signatures'].append({'id':'T263-RESIDUAL-'+slug,'carrier':rid,
                'observer':'receiver-local scope boundary','kernel':debt,
                'zero_means':'supply and verify the named missing data; not a lower lexical score',
                'status':'open','guards':GUARDS,'automatic_promotions':0})

    work_addresses=[]
    for slug,lo,hi,title,evidence in PHASES:
        works=[]
        for n in range(lo,hi+1):
            path=f'work-{n}.md'
            item={'work':n,**pin(path),'title':(ROOT/path).read_text().splitlines()[0].removeprefix('# '),
                  'authority':'fine-grain recovery address; mathematical authority inherited from its evidence'}
            works.append(item);work_addresses.append(item)
        phase=node('phase-'+slug,title,'theory263-plan.md','phase-grouped provenance, not an extra theorem',
                   work_records=works,evidence_receipts=[pin(p) for p in evidence])
        edge('phase-'+slug,phase,center,'phase-grouped-work-provenance','theory263-plan.md')
    insist([r['work'] for r in work_addresses]==list(range(38531,38579)), 'all48 work addresses required exactly once')

    for card in cards:
        binding=card_contract(card);slug='card-'+card['card_id'].lower()
        title=card['card_id']+' / '+card['paper']+' / '+card['scout_record']['result_anchor']
        rid=node(slug,title,MIRROR_CARDS,
                 binding['role'],source_card=card,contact_contract=binding,
                 semantic_executable=False,manual_native_api=None)
        edge(slug,rid,binding['target'],binding['role'],'theory263-corpus-integration.md',
             source_scope_only=True,corrected_blocker=binding['blocker'])
        new['residual_signatures'].append({'id':'T263-RESIDUAL-'+card['card_id'],
            'carrier':rid,'observer':'source contact guard and reopening boundary',
            'kernel':binding['blocker'],'zero_means':'fresh exact source and receiver-local verification of the missing bridge',
            'status':'retained-source-scope','guards':GUARDS,'automatic_promotions':0})

    for coordinate in coords:
        rid=node(coordinate['id'],coordinate['coordinate_type'],CURRENT['coordinates'],coordinate['authority'],
                 typed_coordinate=coordinate['id'])
        edge(coordinate['id'],rid,coordinate['native_target'],'typed-coordinate-address',CURRENT['coordinates'])

    for old_id,new_slug in PARENT_LINKS:
        edge('parent-'+new_slug,old_id,'t263-'+new_slug,'guarded-successor-not-identification',MAIN)
    edge('leaf-positive-information','t263-leaf-tree','t263-leaf-information',
         'positive-weight-Gibbs-log-Hessian-adapter','theory263-leaf-information.md',
         additional_guards=['positive-only; no signed-measure interpretation','finite Gibbs normalization'])
    edge('historical-tree-fisher','rj-tree-Fisher','t263-leaf-information',
         'guarded-successor-not-identification','theory263-leaf-information.md',
         source_role_evidence=pin('theory263-source-search-runs.json'),
         additional_guards=['historical source-role contact prompted a new local proof; retrieval is not proof'])
    for slug,parts,path in [
        ('two-orders',['filtered-roos-transport','resolvent-kernel'],'theory263-transport.md'),
        ('constrained-transposition',['prescribed-comparison','independent-review'],'theory263-comparison.md'),
        ('source-native-boundaries',['corpus','source-fixed-pole','hodge-bridge','metric-fold','leaf-tree'],MAIN),
        ('source-proof-corrections',['source-braid-factor','source-localization-gap'],'theory263-corpus-review.md')]:
        new['higher_cells'].append({'id':'t263-cell-'+slug,'rank':2,'name':slug,
            'incidence':['t263-e-'+p for p in parts],'evidence':path,'guards':GUARDS,
            'status':'guarded mechanism/source-scope diagram, not blanket semantic equivalence',
            'automatic_promotions':0})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    insist(all(e['source'] in ids and e['target'] in ids for e in new['edges']), 'atlas edge endpoint missing')
    for c in COLS:
        insist(len({r['id'] for r in old[c]+new[c]})==len(old[c])+len(new[c]), 'append-only ID collision: '+c)

    overlay=deepcopy(load(PARENT['atlas'])['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory263-two-order-native-comparisons/v1',parent=PARENT['atlas'],
        work=38578,grammar=CURRENT['grammar'],halo='halo-deltas/theory263/manifest.json',
        review_registry={**pin(CURRENT['registry']),'count':coverage['combined_reviewed'],
            'authority':'main-adjudicated source roles only; not mathematical theorem count'},
        coverage_funnel={k:coverage[k] for k in ('historical_population','previously_reviewed','new_selected',
            'source_role_rule_checked','new_reviewed','new_withheld','combined_reviewed','remaining',
            'main_family_decision_groups','main_explicit_decision_groups','source_binding_rejections',
            'source_interpretation_rejections','mathematical_claims_verified','generic_bindings_added')},
        coverage_authority='main-adjudicated family contracts and explicit source-role exceptions; not individually reproved mathematics',
        active_search={'entrypoint':'apoly/theory263_live_search.py','class':'AtlasObjectBoundSearch',
            'implementation_freeze':pin('theory263-search-freeze.json'),'native_objects':pin('theory263-native-objects.json'),
            'default_review_registry':CURRENT['registry'],'all_atlas_records_are_composable':False,
            'automatic_promotions':0},
        coordinate_registry={'metadata':CURRENT['coordinates'],'delta':cm['jsonl'],
            'count':cm['target_count'],'parent_count':cm['parent_count']},
        phase_grouped_work_records={'first':38531,'last':38578,'count':48,'phase_count':len(PHASES),
            'records':work_addresses,'not_additional_theorems':True},
        literature_contacts={'count':24,'authority':'source-scope only; explicit native results remain separate',
            'review':pin(CORPUS),'integration':pin(SUPPLEMENT),'mirror_cards_snapshot':pin(MIRROR_CARDS),
            'distinct_denominators':load(SUPPLEMENT)['counts']},
        main_mathematics=pin(MAIN),
        final_validation={'path':'theory263-validation.json','pin_deferred_to_closure':True,
            'reason':'closure validates and pins publication; publication must not require a circular closure receipt'},
        new_counts={c:len(new[c]) for c in COLS},
        global_counts={c:len(old[c])+len(new[c]) for c in COLS},
        global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']])
    overlay['partially_resolved_parent_frontiers']=list(overlay.get('partially_resolved_parent_frontiers',[]))+[
        {'id':'T262-RESIDUAL-filtered-hpl','scope':'nonzero target differential and strict two-order comparison under supplied uniform complete-module hypotheses',
         'remaining':'native geometric input, arbitrary topology, solid/perfectoid realization and general higher coherence',
         'evidence':'theory263-transport.md'},
        {'id':'T262-RESIDUAL-collision-boundary','scope':'quadratic node refinement, rational bridges and proper localization with factor-two ramification',
         'remaining':'plane-cover node maps, octic join, fourfold nonvanishing and singular regulator',
         'evidence':'theory263-hodge-bridge.md'}]
    target={**overlay,**{c:old[c]+new[c] for c in COLS}}
    deltas,collections={},{}
    for c in COLS:
        n=len(old[c]);raw=''.join(canonical({'collection':c,'ordinal':n+i,'payload':r})+'\n' for i,r in enumerate(new[c])).encode()
        path=f'atlas-deltas/theory263/atlas/{c}.jsonl';outputs[path]=raw
        deltas[c]={'path':path,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[c])}
        collections[c]={'parent_length':n,'delta_length':len(new[c]),'target_length':n+len(new[c]),
                        'target_collection_digest':digest_value(target[c])}
    manifest={'format_version':2,'parent_manifest':PARENT['atlas'],
        'parent_manifest_sha256':file_sha(ROOT/PARENT['atlas']),'parent_semantic_digest':digest_value(old),
        'top_level_overlay':overlay,'deltas':deltas,'collections':collections,
        'target_semantic_digest':digest_value(target)}
    outputs[CURRENT['atlas']]=json_data(manifest)
    report={'schema':'Theory263Publication-v1','parent':{k:pin(v) for k,v in PARENT.items()},
        'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],
        'grammar_added':len(grammar),'coordinates_added':len(coords),'work_addresses':48,'work_phase_nodes':len(PHASES),
        'source_card_contacts':24,'source_role_coverage':coverage['combined_reviewed'],
        'coverage_funnel':overlay['coverage_funnel'],'main_mathematics':pin(MAIN),
        'automatic_promotions':0,'all_generic_grammar_semantic_executable':False,
        'pins':{k:{'path':v,'sha256':sha256(outputs[v]).hexdigest() if v in outputs else file_sha(ROOT/v)}
                for k,v in CURRENT.items()},
        'append_only_policy':'parent files and pre-existing unequal artifacts are never rewritten',
        'validation_receipt_reserved':'theory263-validation.json; no circular precondition'}
    outputs['theory263-publication.json']=json_data(report)
    return outputs,report,manifest


def build():
    outputs,report,manifest=prepare()
    # Reject every collision before the first write, rather than leaving a
    # partially published set when a late artifact would conflict.
    for path,data in outputs.items():
        insist(not (ROOT/path).exists() or (ROOT/path).read_bytes()==data,
                'append-only artifact collision before publication: '+path)
    parent_before={p:file_sha(ROOT/p) for p in PARENT.values()}
    for path,data in outputs.items(): install(path,data)
    insist(digest_value(fast_materialize(CURRENT['atlas']))==manifest['target_semantic_digest'],
            'published atlas reconstruction digest mismatch')
    insist(all(file_sha(ROOT/p)==h for p,h in parent_before.items()),'historical parent mutated')
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__=='__main__':
    build()
