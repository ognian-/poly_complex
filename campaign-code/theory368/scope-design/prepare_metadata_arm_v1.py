#!/usr/bin/env python3
"""Freeze298 standalone metadata proposals and exact data/code expectations.

No retrieval/index/Source imports or query are executed in this preparation.
"""
import ast
from hashlib import sha256
from pathlib import Path

from common_v1 import ROOT, OWN, digest, escape, now, pin, read, manifest_reference, write_new
from lexical_v1 import lexical_bounds, short_query

ROOT_MODULES = ('theory267_retrieval','theory323_source','theory253_global_index','theory269_source_annotations')


def external_pin(path):
    p = Path(path)
    h = sha256()
    with p.open('rb') as stream:
        for block in iter(lambda:stream.read(1 << 20),b''):
            h.update(block)
    return dict(path=str(p),bytes=p.stat().st_size,sha256=h.hexdigest())


def module_closure():
    found, todo = set(), list(ROOT_MODULES)
    while todo:
        name = todo.pop()
        p = ROOT / 'apoly' / (name + '.py')
        if name in found or not p.is_file():
            continue
        found.add(name)
        for node in ast.walk(ast.parse(p.read_text())):
            if isinstance(node,ast.Import):
                todo.extend(a.name for a in node.names if '.' not in a.name)
            elif isinstance(node,ast.ImportFrom) and node.module and '.' not in node.module:
                todo.append(node.module)
    if any('live_search' in n or n.endswith('_interfaces') for n in found):
        raise ValueError('Standalone import graph reaches a live/native owner')
    return [pin(ROOT / 'apoly' / (n + '.py')) for n in sorted(found)]


def expected_data_graph(config):
    """Freeze manifest chains and expected canonical sources without constructors."""
    expectations = {}
    def add(path, expected=None):
        actual = pin(path)
        if expected is not None and actual['sha256'] != expected:
            raise ValueError('Changed source link: ' + path)
        old = expectations.get(path)
        if old is not None and old != actual:
            raise ValueError('Conflicting data pin')
        expectations[path] = actual
    path = config['data']['atlas']
    while True:
        add(path); d = read(path)
        for row in d['deltas'].values():
            add(row['path'],row['file_sha256'])
        if not d.get('parent_manifest'):
            add(d['parent'],d['parent_file_sha256']); break
        add(d['parent_manifest'],d['parent_manifest_sha256'])
        path = d['parent_manifest']
    path = config['data']['grammar']
    while True:
        add(path); d = read(path); add(d['delta_path'],d['delta_sha256'])
        if not d.get('parent_manifest'):
            add(d['parent']); break
        add(d['parent_manifest'],d['parent_manifest_sha256']); path = d['parent_manifest']
    path = config['data']['coordinates']
    while True:
        add(path); d = read(path); add(d['jsonl'],d['jsonl_sha256'])
        if not d.get('parent_delta'):
            first = int(Path(path).stem.split('-')[0].removeprefix('theory'))
            if d.get('parent_count',0):
                add('theory196-coordinate-registry.json'); base = read('theory196-coordinate-registry.json')
                add(base['jsonl'],base['jsonl_sha256'])
                for number in range(196,first):
                    m = 'theory' + str(number) + '-coordinate-delta.json'; add(m); z = read(m); add(z['jsonl'],z['jsonl_sha256'])
            break
        path = d['parent_delta'].replace('.jsonl','.json')
    for path in ('theory266-coordinate-erratum.json','theory267-coordinate-bindings.json','theory269-source-clarifications.json','theory367-metadata-family-map-v1.json'):
        add(path)
    return list(expectations.values())


def main():
    portfolio_path = 'campaign-code/theory368/scope-design/prospective-portfolio-v2.json'
    portfolio, view = read(portfolio_path), read('campaign-code/theory368/scope-design/assignment-view-v1.json')
    config_path = 'campaign-code/theory368/baseline/configuration.json'
    config = read(config_path)
    extra, used = [], {r['query'] for r in portfolio['requests']}
    def append(identity,question,parents,manifest,address,record):
        query, extraction = short_query(question,identity,used)
        extra.append(dict(request_id='new-discovery.' + identity,kind='new-discovery',identity=identity,
            full_prospective_question=question,query=query,lexical_extraction=extraction,
            lexical_bounds=lexical_bounds(query),target_parent_ids=parents,
            full_context=manifest_reference(manifest,address,record),
            exact_original_parent_question=False,new_discovery_separate_from_original293=True,
            constructor_selected=False,limit_per_arm=4,native_checker_budget=0,automatic_promotions=0))
    powerpath = 'campaign-code/theory368/root/topological-power-proposal-v1.json'
    power = read(powerpath)
    append('actual-topological-power-Frobenius',power['question'],[power['parent']],pin(powerpath),'',power)
    annalspath = 'campaign-code/theory368/root/annals2003-source-pin-v1.json'; annals = read(annalspath)
    append('actual-arrangement-flatwise-genericity',annals['prospective_proposal'],
        ['poly-affine-period-compactification','t356-source-inseparable'],pin(annalspath),'',annals)
    geometrypath = 'campaign-code/theory368/geometry/pre-constructor-source-proposal-v1.json'; geometry = read(geometrypath)
    qi, q = next((i,row) for i,row in enumerate(geometry['parents']) if row['mechanism_id'] == 'pinch-additive-observer')
    append('actual-Q-compatible-pinch',q['prospective_question'],[q['parent'],'t356-source-inseparable'],pin(geometrypath),'/parents/' + str(qi),q)
    mixedpath = 'campaign-code/theory368/geometry/prospective-feedback-proposals-v1.json'; mixed = read(mixedpath)
    mi, m = next((i,row) for i,row in enumerate(mixed['proposals']) if row['proposal_id'] == 'mixed-biquadratic-CM7-external-switch')
    append('mixed-biquadratic-CM7-external-switch',m['question'],m['parents'],pin(mixedpath),'/proposals/' + str(mi),m)
    nygaardquestion = 'For actual geometric projectiveP^d higher-cut Nygaardcone, do compatible reduction maps on ALLW_n kill finitekernel tails and reconstruct p-completecone without solid/infinitegeometrictower claims?'
    nygaard = dict(schema='Theory368RootProspectiveNygaardTowerQuestion-v1',question=nygaardquestion,
        requested_by='/root',constructor_selected=False,automatic_promotions=0,
        guards=['Actual geometric projective carrier and higher-cut cone.','All finite Witt lengths and compatible reduction maps retained.','p-complete arithmetic cone does not imply a solid or infinite geometric tower bridge.'],
        parents=['prismatic-filtered-native-receiver','t356-source-filtration'])
    np = write_new(OWN / 'nygaard-tower-proposal-v1.json',nygaard)
    append('all-Witt-length-Nygaard-compatible-limit',nygaardquestion,nygaard['parents'],np,'',nygaard)
    ep = write_new(OWN / 'new-discovery-requests-v1.json',dict(schema='Theory368AdditionalProspectiveSourceQuestions-v1',
        automatic_promotions=0,requests=extra,count=len(extra),original293_unchanged=True,
        constructor_selection_status='All five frozen as questions before standalone arm execution; exact claim authority still pending.'))
    root_digest = pin(config['data']['atlas'])['sha256']
    db = Path('/tmp/poly-complex/theory361-atlas') / root_digest / 'index.sqlite'
    if not db.is_file():
        raise ValueError('Existing current367 immutable cache is unavailable; do not create/adopt a cache')
    external = [external_pin(db),external_pin(db.parent / '.entry.json'),external_pin(db.parents[1] / '.owner.json')]
    data = expected_data_graph(config)
    code = [pin(OWN / n) for n in ('common_v1.py','lexical_v1.py','prepare_metadata_arm_v1.py','run_metadata_arm_v1.py')]
    modules = module_closure()
    for name in ('metadata-arm-v1','metadata-arm-resume-v2'):
        for kind in [*{r['kind'] for r in portfolio['requests']},'new-discovery']:
            (OWN / 'runs' / name / 'queries' / kind).mkdir(parents=True,exist_ok=True)
    plan = dict(schema='Theory368StandaloneCurrentMetadataArmPlan-v1',created_utc=now(),automatic_promotions=0,
        baseline_commit='77ef030f07ee498aeaf6f03d5292e29c9c40a21c',
        original_full_source_portfolio=pin(portfolio_path),additional_questions=ep,
        original_request_count=293,new_discovery_request_count=5,total_request_count=298,
        immutable_database=external[0],existing_entry_owner=external[1],existing_cache_owner=external[2],
        existing_shared_lease_path=str(db.parent / '.lease'),cache_root_digest=root_digest,
        configuration=pin(config_path),complete_context=pin('campaign-code/theory368/scope-design/assignment-view-v1.json'),
        execution_scope=portfolio['authoritative_scope'],opening_gate=portfolio['opening_gate'],blind_packet=portfolio['blind_packet'],
        canonical_data_pins=data,code_pins=code,public_helper_import_closure=modules,
        public_helpers=['theory267_retrieval.DeterministicTextIndex','theory323_source.metadata_rows','theory323_source.annotate','theory253_global_index.grammar_chain','theory253_global_index.coordinate_chain'],
        sqlite_open='Existing database only; URI mode=ro&immutable=1; existing .lease O_RDONLY shared lock; no managed-cache constructor/admission/prune/build.',
        index_seal='Initial/final complete rows/features/postings/concepts canonical hashes only; no whole-index digest per question.',
        proposal_policy='Public deterministic unchanged normalized-score order; complete eligible metadata pool retained; raw cap4 and first-per-exact-root-reviewed-family cap4 compared. Every source row/annotation and complete question guards retained.',
        query_limit=300,display_cap_per_arm=4,native_checker_budget=0,
        no_Source_owner_import_or_initialization=True,no_cache_or_mirror_mutation=True,
        omitted_full_Source_arms=['ancestor raw Source arms','reviewed role/card registry','QuestionLowerer/interpretations','external literature cards','mechanism contracts','literal native guard/binding engine'],
        authority='Standalone current pinned metadata-arm retrieval only. This is not full Source, a permanent owner-mutation check, source theorem verification, native construction or promotion.',
        first_origin_boundary='Actual standalone metadata question/proposal capture precedes new constructor choice if the relevant constructor remains unselected. It supplies no retrospective first-origin credit for inherited mathematical discoveries.',
        full_Source293_separately_mandatory=True,runner_status='Unstarted; root static review and explicit release required.')
    pp = write_new(OWN / 'metadata-arm-plan-v1.json',plan)
    write_new(OWN / 'metadata-arm-ready-template-v1.json',dict(schema='Theory368StandaloneCurrentMetadataArmReady-v1',
        authorized_by='/root',root_reviewed=False,static_import_boundary_reviewed=False,arm_execution_authorized=False,
        plan=pp,runner=pin(OWN / 'run_metadata_arm_v1.py'),automatic_promotions=0))
    print(dict(status='PREPARED-NOT-RUN',requests=298,plan=pp,canonical_data_pins=len(data),helper_modules=len(modules)))


if __name__ == '__main__':
    main()
