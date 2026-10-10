#!/usr/bin/env python3
"""Create inactive advisory code drafts; no imports of any search module.

All outputs remain runtime-draft-* siblings of this file. Root must review,
materialize actual publication inputs and separately install/seal each draft.
"""
from pathlib import Path
import ast
import datetime
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(name):
    p = ROOT / name
    data = p.read_bytes()
    return dict(path=name, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def emit(name, value):
    p = OUT / name
    assert name.startswith('runtime-draft-') and not p.exists()
    if isinstance(value, str):
        if name.endswith('.py'):
            ast.parse(value, filename=str(p))
        p.write_text(value)
    else:
        p.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return pin(str(p.relative_to(ROOT)))


input_names = ['apoly/theory367_live_search_current.py', 'apoly/theory367_source.py',
               'apoly/theory368_batch_planned_live_search.py', 'apoly/theory368_verified_pin_snapshot.py',
               'apoly/theory324_search.py', 'apoly/continuation_search_extension.py',
               'theory367-search-current-v2.json', 'theory367-search-manual-v2.md',
               'theory367-search-revision-dependencies.json', 'theory367-runtime-dependencies-v2.json',
               'theory368-batch-plan-search-revision-dependencies.json',
               'theory367-metadata-family-map-v1.json', 'theory367-question-context-v1.json',
               'theory344-inherited-declaration-correction.json',
               'campaign-code/theory368/profile/runtime-result-v3.json',
               'campaign-code/theory368/recurrent/final-preparation/final-advisory-packet-v1.json']
inputs = emit('runtime-draft-input-pins-v1.json', {
    'schema': 'Theory368InactiveRuntimeDraftInputs-v1',
    'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'automatic_promotions': 0, 'actual_current_remains': 'Theory367', 'Source_instances': 0,
    'new_owner_draft': True, 'inputs': [pin(n) for n in input_names],
    'authority': 'Read-only current source inspection and future installation design; no actual368 current activation.'})

# Identical full-pool scoring and first-family ordering; only explicit version
# addresses/schema change. Root materializes a reviewed exact-ID inventory.
family = (ROOT / 'apoly/theory367_source.py').read_text()
family = family.replace("FAMILY_PATH='theory367-metadata-family-map-v1.json'", "FAMILY_PATH='theory368-metadata-family-map-v1.json'")
family = family.replace("FAMILY_SHA='ec4b5583dcb43dd0b7a1e5b8c87d7252b39ca0b2bcff1825bdfa5655a34190d7'", "FAMILY_SHA='PENDING'")
family = family.replace("schema='Theory367FullScoredMetadataFamilies-v1'", "schema='Theory368FullScoredMetadataFamilies-v1'")
family = family.replace('"""Complete scored metadata pool', '"""INACTIVE DRAFT: complete scored metadata pool', 1)
family_ref = emit('runtime-draft-family-v1.py', family)

source = '''"""INACTIVE draft of explicit current368 advisory Source; no native additions.

Built before the new owner's capture, directly over the same inherited366/358
federation. It does not mutate or replace an initialized historical Source.
"""
from copy import deepcopy
import json

import theory367_live_search_current as legacy
from theory368_source import FamilyPortfolio, digest, _index_identity
from continuation_search_extension import question_context
from theory257_adjudication import ROOT

CONTEXT_PATH='theory368-question-context-v1.json'
EXTERNAL_PATH='theory368-external-sourcecards-v1.json'
MECHANISM_PATH='theory368-mechanism-contracts-v1.json'
ADJUDICATION_PATH='theory368-commitment-adjudication-v1.json'
SOURCE_CONTEXT_PATH='theory368-source-context-manifest-v1.json'
MAIN_PATH='theory368-main-integration.md'
PUBLICATION_PATH='theory368-publication.json'


def code_identity(function):
    function = getattr(function, '__func__', function)
    return function, getattr(function, '__code__', None)


def activation():
    return (CONTEXT_PATH, EXTERNAL_PATH, MECHANISM_PATH, ADJUDICATION_PATH,
            SOURCE_CONTEXT_PATH, MAIN_PATH, PUBLICATION_PATH)


class Source:
    def __init__(self, parent, owner):
        self.parent = parent
        self.owner = owner
        self.external = legacy.ExternalSourceCards(EXTERNAL_PATH)
        inventory = json.loads((ROOT / MECHANISM_PATH).read_text())
        legacy._validate_mechanism_inventory(inventory)
        self.mechanism_inventory = inventory
        self.mechanisms = legacy.DeterministicTextIndex(inventory['contracts'], concepts=True)
        self.family_portfolio = FamilyPortfolio(owner._eager.metadata)
        self._sealed_activation = activation()
        self._sealed_objects = (self.parent, self.owner, self.external, self.external.inventory,
                               self.external.index, self.mechanism_inventory, self.mechanisms,
                               self.family_portfolio)
        self._sealed_helpers = tuple(code_identity(fn) for fn in
                                    (digest, _index_identity, question_context, activation,
                                     code_identity, legacy._validate_mechanism_inventory))
        self._sealed_operations = tuple(code_identity(fn) for fn in
                                       (self.query, self.verify_extra, self._extra_data,
                                        self.external.query, self.external.index.search,
                                        self.mechanisms.search))
        self._sealed_extra_data = self._extra_data()

    def __getattr__(self, name):
        return getattr(self.parent, name)

    def _extra_data(self):
        return (digest(self.external.inventory), _index_identity(self.external.index),
                digest(self.mechanism_inventory), _index_identity(self.mechanisms),
                digest([(row[0], row[1], row[2]) for row in
                        legacy.INHERITED_NATIVE_SPECS + legacy.NEW_NATIVE_SPECS]))

    def verify_extra(self):
        objects = (self.parent, self.owner, self.external, self.external.inventory,
                   self.external.index, self.mechanism_inventory, self.mechanisms,
                   self.family_portfolio)
        if activation() != self._sealed_activation or any(a is not b for a, b in zip(objects, self._sealed_objects)):
            raise ValueError('current368 source activation or inventory object changed')
        if tuple(code_identity(fn) for fn in
                 (digest, _index_identity, question_context, activation,
                  code_identity, legacy._validate_mechanism_inventory)) != self._sealed_helpers:
            raise ValueError('current368 source helper or code changed')
        if tuple(code_identity(fn) for fn in
                 (self.query, self.verify_extra, self._extra_data, self.external.query,
                  self.external.index.search, self.mechanisms.search)) != self._sealed_operations:
            raise ValueError('current368 source operation or code changed')
        if self._extra_data() != self._sealed_extra_data:
            raise ValueError('current368 source inventory, index or literal port metadata changed')

    def query(self, question, *, limit=4, **intent):
        with self.owner._verification_lock:
            self.owner.verify()
            try:
                raw = deepcopy(self.parent.query(question, limit=limit, **intent))
                result = deepcopy(raw)
                result['raw_source_result'] = raw
                result['reviewed_metadata_families'] = self.family_portfolio.query(question, limit)
                result['retained_question_context'] = question_context(CONTEXT_PATH, question)
                result['current_root_adjudication'] = ADJUDICATION_PATH
                result['current_source_context_manifest'] = SOURCE_CONTEXT_PATH
                result['reviewed_external_source_candidates'] = self.external.query(question, limit)
                result['reviewed_portable_native_contracts'] = dict(
                    manifest=MECHANISM_PATH, automatic_promotions=0,
                    automatic_receiver_adapter=False, proposal_service_extension=False,
                    full_contract_inventory=deepcopy(self.mechanism_inventory),
                    advisory_mechanism_candidates=self.mechanisms.search(question, limit),
                    semantic_execution=False, written_recipes_are_native_ports=False)
                result['reviewed_literal_finite_ports'] = dict(
                    contract='theory367-operational-contract-v2.json',
                    ports=[dict(name=row[0], input_sort=row[1], output_sort=row[2])
                           for row in legacy.NEW_NATIVE_SPECS],
                    inherited_version=367, new_native_rules=0,
                    input_inferred_from_question=False, SourceCard_cast=False,
                    automatic_promotions=0)
                result['continuation_authority_boundary'] = dict(
                    main_integration=MAIN_PATH, publication=PUBLICATION_PATH,
                    inherited_native_rules_unchanged=True, inherited_native_rules=427,
                    inherited_native_interfaces=439, new_native_rules=0,
                    new_native_interfaces=0, native_rules=427, native_interfaces=439,
                    finite_arithmetic_only=True,
                    explicit_literal_native_ports=[row[0] for row in
                        legacy.INHERITED_NATIVE_SPECS + legacy.NEW_NATIVE_SPECS],
                    native_input_inferred=False, analytic_proofs_executed=False,
                    written_recipes_are_native_ports=False, automatic_promotions=0)
            finally:
                self.owner.verify()
            return result
'''
source_ref = emit('runtime-draft-source-v1.py', source)

backend = (ROOT / 'apoly/theory368_batch_planned_live_search.py').read_text()
backend = backend.replace('"""Unactivated one-shot owner draft over current Theory367 data and sources.',
                          '"""INACTIVE draft: new one-shot owner over actual368 publication data and sources.', 1)
backend = backend.replace('import theory368_verified_pin_snapshot as planned_helper',
                          'import theory368_verified_pin_snapshot as planned_helper\nimport theory368_current_source as current_source')
backend = backend.replace("EXTENSION_PATH='theory368-batch-plan-search-revision-dependencies.json'", "EXTENSION_PATH='theory368-search-revision-dependencies.json'")
backend = backend.replace("EXTENSION_SHA='c1d5cd16ac37e19cfb0e33548f1a44c262aecf0cccdf08d62e7b0327eb96ab42'", "EXTENSION_SHA='PENDING'")
backend = backend.replace("BACKEND_PATH='apoly/theory368_batch_planned_live_search.py'", "BACKEND_PATH='apoly/theory368_live_search_current.py'")
backend = backend.replace('CURRENT=deepcopy(legacy.CURRENT)', '''CONFIG_PATH='theory368-search-current-v1.json'
MANUAL_PATH='theory368-search-manual-v1.md'
CURRENT=dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
             grammar='atlas-deltas/theory368/grammar-manifest.json',
             coordinates='theory368-coordinate-delta.json',
             registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def _current_source_contract():
    return (current_source.Source, current_source.FamilyPortfolio,
            _code_identity(current_source.Source.__init__),
            _code_identity(current_source.Source.query),
            _code_identity(current_source.Source.verify_extra),
            _code_identity(current_source.Source._extra_data),
            _code_identity(current_source.activation),
            _code_identity(current_source.code_identity))''')
backend = backend.replace('self._current365_source = legacy.Source(', 'self._current365_source = current_source.Source(')
backend = backend.replace('Exact same current367 wrapper, parent366 wrapper and358 source.',
                          'New current368 wrapper, exact parent366 wrapper and358 source.')
backend = backend.replace('deepcopy(CURRENT))\n        self._sealed_planned_helper',
                          'deepcopy(CURRENT), CONFIG_PATH, MANUAL_PATH)\n        self._sealed_current_source_helper = _current_source_contract()\n        self._sealed_planned_helper')
backend = backend.replace('CURRENT) != self._sealed_planned_activation:', 'CURRENT, CONFIG_PATH, MANUAL_PATH) != self._sealed_planned_activation:')
backend = backend.replace('verify_revision, _helper_contract, _code_identity,', 'verify_revision, _helper_contract, _code_identity, _current_source_contract,')
backend = backend.replace("        if _helper_contract() != self._sealed_planned_helper:\n", "        if _current_source_contract() != self._sealed_current_source_helper:\n            raise SnapshotRejected('current368 Source class or helper code changed')\n        self._current365_source.verify_extra()\n        if _helper_contract() != self._sealed_planned_helper:\n")
backend_ref = emit('runtime-draft-backend-v1.py', backend)

# A separate CLI code copy owns all globals; no historical cli.dispatch patch.
cli = (ROOT / 'apoly/theory324_search.py').read_text()
cli = cli.replace('Theory324 maintained read-only search CLI', 'INACTIVE draft Theory368 maintained read-only search CLI', 1)
cli = cli.replace("    if args.command in ('query','grammar','coordinates'):bounded(args.limit,1,16,'limit')", '''    if args.command=='mechanisms':
        from theory358_mechanisms import ReviewedMechanismService
        return ReviewedMechanismService().run(read_json(args.state), round_id=args.round_id,
            allow_missing=args.abductive, limit=args.limit, index_limit=args.index_limit)
    if args.command in ('query','grammar','coordinates'):bounded(args.limit,1,16,'limit')''')
cli = cli.replace("'commands':['info','query','interfaces','native','chart','grammar','coordinates']", "'commands':['info','query','interfaces','native','chart','grammar','coordinates','mechanisms']")
cli = cli.replace('    return p\n\n\ndef main(argv=None):', '''    m=sub.add_parser('mechanisms',help='inherited reviewed proposal service, explicit typed state; no promotion')
    m.add_argument('--state',required=True);m.add_argument('--round-id',required=True)
    m.add_argument('--abductive',action='store_true');m.add_argument('--limit',type=int,default=4)
    m.add_argument('--index-limit',type=int,default=16)
    return p


def attach_declaration_cautions(result,args,config):
    if config['backend']!='theory368_live_search_current':return result
    path=ROOT/'theory344-inherited-declaration-correction.json'
    if sha(path)!='c6f7dced44a181a4081998870c37a70570a8bd63170b7e455606b4c58e8b36fd':
        raise ValueError('changed inherited current declaration correction')
    correction=read_json(path)
    result['current_declaration_cautions']=[correction]
    if args.command=='grammar':
        for row in result['matches']:
            if row['declaration']['id'] in correction['affected_declarations']:
                row['active_current_authority_annotation']=correction
    if args.command=='coordinates':
        for row in result['matches']:
            if row['declaration']['id']==correction['coordinate_clarification']['id']:
                row['active_coordinate_scope_clarification']=correction['coordinate_clarification']
    return result


def main(argv=None):''')
cli = cli.replace("('request','given','goal','overlay','adapters','axes_json')", "('request','given','goal','overlay','adapters','axes_json','state')")
cli = cli.replace('        result=dispatch(args,config)\n', '        result=attach_declaration_cautions(dispatch(args,config),args,config)\n')
cli_ref = emit('runtime-draft-cli-v1.py', cli)

bindings_ref = emit('runtime-draft-exact-binding-v1.py', '''"""Pure draft exact-ID family extension. Root provides the binding evidence.

No regex, substring, semantic text inference, Source instance or native alias.
Not called by a live owner. Absence of a source ID is not a negative theorem.
"""
from copy import deepcopy


def append_exact_bindings(parent_map, binding_packet, actual_metadata_ids, exact_questions):
    if (binding_packet.get('adjudicated_by')!='root'
            or binding_packet.get('root_review_accepted') is not True
            or type(binding_packet.get('automatic_promotions')) is not int
            or binding_packet['automatic_promotions']!=0):
        raise ValueError('explicit root-reviewed exact display bindings required')
    result=deepcopy(parent_map)
    result['schema']='Theory368ExactMetadataDisplayFamilies-v1'
    result['families']=deepcopy(parent_map['families'])
    lookup={ident:family['family'] for family in result['families'] for ident in family['exact_metadata_ids']}
    families={family['family']:family for family in result['families']}
    for binding in binding_packet['bindings']:
        ident=binding['metadata_id'];cid=binding['commitment_id']
        family='registered-question:'+cid
        if (type(ident) is not str or ident not in actual_metadata_ids
                or cid not in exact_questions or binding['original_question']!=exact_questions[cid]
                or binding.get('family_is_mathematical_equivalence') is not False
                or not binding.get('exact_record_reference') or not binding.get('receiver_guard_reference')):
            raise ValueError('actual exact occurrence, original question and retained guard references required')
        if ident in lookup and lookup[ident]!=family:
            raise ValueError('exact occurrence has conflicting display family')
        if family not in families:
            row=dict(family=family,commitment_id=cid,original_question=exact_questions[cid],
                     exact_metadata_ids=[],meaning='Exact retained parent-question display only; no sibling guard/proof equivalence.')
            result['families'].append(row);families[family]=row
        if ident not in lookup:
            families[family]['exact_metadata_ids'].append(ident);lookup[ident]=family
        families[family].setdefault('new_exact_binding_evidence',[]).append(deepcopy(binding))
    result['adjudicated_by']='root';result['automatic_promotions']=0
    result['policy']=deepcopy(parent_map['policy'])
    result['new_binding_packet']=deepcopy(binding_packet)
    return result
''')

cfg = json.loads((ROOT / 'theory367-search-current-v2.json').read_text())
cfg.update(schema='Theory368CurrentSearch-v1', backend='theory368_live_search_current',
           entrypoint='apoly/theory368_search.py',
           data=dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
                     grammar='atlas-deltas/theory368/grammar-manifest.json',
                     coordinates='theory368-coordinate-delta.json',
                     registry='adjudication/theory267/operational-records-v1.jsonl.gz'),
           current_context_publication='theory368-publication.json',
           current_root_adjudication='theory368-commitment-adjudication-v1.json',
           retained_question_context='theory368-question-context-v1.json',
           source_context_manifest='theory368-source-context-manifest-v1.json',
           documentation_revision='theory368-v1', immutable_configuration='theory368-search-current-v1.json',
           immutable_manual='theory368-search-manual-v1.md', manual='theory368-search-manual-v1.md',
           status='INACTIVE advisory design template: root publication, sealing, installation and actual checks required.',
           draft_only=True, actual_current368_installed=False)
cfg['runtime_revision']=dict(path='theory368-search-revision-dependencies.json',
    digest_location='sole EXTENSION_SHA in activated backend plus independently pinned readiness receipt; no cyclic config self-hash',
    native_rules=427,native_interfaces=439,inherited_native_rules=427,inherited_native_interfaces=439,
    new_native_rules=0,new_native_interfaces=0,inherited_rules_unchanged=True,
    operational_contract='theory367-operational-contract-v2.json',
    authority='New owner/data/source version with full inherited authorization and permanent-poison guards; written recipes/source cards remain advisory.')
cfg['data_dependency']=dict(path='theory368-search-data-dependencies-v1.json',sha256='PENDING_ROOT_MATERIALIZATION')
cfg['explicit_literal_arithmetic_ports']=dict(cfg['explicit_literal_arithmetic_ports'],
    new_native_rules=0,new_native_interfaces=0,inherited_version=367)
cfg['reviewed_written_mechanism_branch']=dict(manifest='theory368-mechanism-contracts-v1.json',
    contracts='PENDING_ROOT_ACTUAL_COUNT',semantic_executable=False,automatic_promotions=0,
    native_input_inferred=False,result_arm='reviewed_portable_native_contracts',backend_method='Source.query')
cfg['reviewed_external_source_branch']=dict(manifest='theory368-external-sourcecards-v1.json',
    cards='PENDING_ROOT_ACTUAL_COUNT',authority='Selected guarded primary foundations; no native inputs',mirrored_corpus_counts_changed=False)
cfg['reviewed_metadata_family_branch']=dict(cfg['reviewed_metadata_family_branch'],manifest='theory368-metadata-family-map-v1.json')
cfg['inherited_recurrent_lanes']=cfg['recurrent_lanes']
cfg['recurrent_lanes']=dict(automatic_promotions=0,blind='campaign-code/theory368/blind/freeze-v1.json',
    conditioned='halo-deltas/theory368/manifest.json',corpus=['theory368-source-context-manifest-v1.json'],
    orthogonal='campaign-code/theory368/review/conditioned-halo/orthogonal-exact-source-probe-v1.json',
    trajectory='campaign-code/theory368/recurrent/final-preparation/final-advisory-packet-v1.json',closure_required=True)
cfg['inherited_frozen_completed_watch_configuration']=cfg.pop('frozen_completed_watch_configuration')
cfg['completed_prepublication_watch']=dict(receipt='PENDING_ACTUAL_SOURCE293_RECEIPT',
    current_data_version=367,preconstructor_metadata_questions=301,
    full_Source_watch_is_later_feedback=True,retrospective_first_origin=False)
cfg['inherited_same_backend_data_command_text_refinement']=cfg.pop('same_backend_data_command_text_refinement')
cfg_ref = emit('runtime-draft-current-v1.json', cfg)

expected_outputs = [family_ref, source_ref, backend_ref, cli_ref, bindings_ref, cfg_ref]
plan = dict(schema='Theory368InactiveSearchInstallationDesign-v1', automatic_promotions=0,
    input_pins=inputs, status='advisory draft; no installation performed', Source_instances=0,
    draft_code_and_configuration=expected_outputs,
    install_files=[dict(prepared=family_ref['path'],install='apoly/theory368_source.py'),
                   dict(prepared=source_ref['path'],install='apoly/theory368_current_source.py'),
                   dict(prepared=backend_ref['path'],install='apoly/theory368_live_search_current.py'),
                   dict(prepared=cli_ref['path'],install='apoly/theory368_search.py')],
    root_only_authority=True,new_native_rules=0,new_native_interfaces=0,native_rules=427,native_interfaces=439,
    data_and_source_epoch='Actual368, with inherited267 registry and unchanged federation/native services',
    prerequisites=['Original293 full-Source watch completed and every owner closed.',
                   'Root receiver-local adjudication, reviewed written inventory, all63 exact parent contexts and804 full current-facet references frozen.',
                   'Atlas/grammar/coordinate/source data and inherited aliases published append-only.',
                   'Fresh runtime draft independent review and actual publication counts/paths materialized.'],
    dependency_DAG=[
        dict(node='mathematical-publication',depends_on=['root-main-integration','manual-adjudications','exact-proof-receipts','source-pins']),
        dict(node='source-inventories-and-family-map',depends_on=['mathematical-publication','literal-root-reviewed-exact-occurrence-bindings']),
        dict(node='data-dependency-manifest',depends_on=['mathematical-publication','source-inventories-and-family-map']),
        dict(node='activated-family-helper-and-source',depends_on=['source-inventories-and-family-map']),
        dict(node='immutable-config-and-manual',depends_on=['data-dependency-manifest','materialized-current-paths-and-counts']),
        dict(node='extension-manifest',depends_on=['data-dependency-manifest','activated-family-helper-and-source','immutable-config-and-manual','root-code-review','normalized-PENDING-backend','inherited-full-pin-union']),
        dict(node='activated-backend',depends_on=['extension-manifest']),
        dict(node='readiness-receipt',depends_on=['activated-backend','extension-manifest','immutable-config-and-manual']),
        dict(node='actual-operator-and-hostile-receipts',depends_on=['readiness-receipt']),
        dict(node='default-routing-and-final-activation',depends_on=['actual-operator-and-hostile-receipts'])],
    sealing_rules=['No extension digest inside config that the same extension pins.',
                   'Family data SHA activates only FAMILY_SHA before family helper is pinned.',
                   'Normalized backend SHA with exactly one EXTENSION_SHA=PENDING avoids backend self-cycle.',
                   'Full extension pins actual family/source/CLI/helpers, immutable config/manual, root main integration, scientific admissions, source context, exact63 questions/current-facet references, atlas/grammar/coordinates and all inherited source/alias pins.',
                   'Do not pin future closure/current-watch receipts before they exist; append a later publication receipt instead.',
                   'Create/cache/output paths before initialization and close owners before publication/default/Git changes.'],
    source_assembly=['Begin at same Parent362 construction boundary; do not initialize367 and replace its sealed Source or snapshot.',
                     'Use identical367 native_engine/catalogue/services and inherited366-over358 source federation over the newly supplied current368 eager data.',
                     'Install one new368 Source/family version before capture. The inner raw result preserves inherited source branches.',
                     'New Source overlays current368 contexts/cards/written recipes and explicit inherited finite-port authority only.',
                     'Retain shared raw eligible-pool scoring/first-family ordering; extend display grouping only with literal root-adjudicated occurrence bindings.',
                     'New extra inventory/index/callable guards supplement complete inherited native, row/posting/POLICY, pin and permanent poison guards.'],
    exact_residual_binding='Optional explicit root-reviewed exact occurrence bindings on changed metadata data. Never regex/history-prefix/semantic-equivalence grouping; preserve every sibling full record/guard/proof and original score. New direct367/368 parent IDs and exact historical residual IDs need actual record/guard references.',
    manual_current_field_routes={k:cfg[k] for k in ('backend','entrypoint','data','current_context_publication','current_root_adjudication','retained_question_context','source_context_manifest','manual','immutable_configuration','recurrent_lanes')},
    measured_speed_boundary='Existing paired full questions support approximately20% on this single comparison only; metadata-batch6.6 factor is not a full-query factor. Changed368 data/cards/pins require their own timings.',
    config_is_template_not_actual_installation=True)
plan_ref = emit('runtime-draft-installation-plan-v1.json', plan)
emit('runtime-draft-generation-receipt-v1.json', dict(schema='Theory368InactiveRuntimeDraftGeneration-v1',
    status='PASS-static-generation-only',inputs=inputs,code=pin(str(Path(__file__).relative_to(ROOT))),
    plan=plan_ref,files=expected_outputs,Source_imports=0,Source_instances=0,native_calls=0,
    global_or_mirror_mutations=0,actual_current368_installed=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS-static-generation-only',drafts=len(expected_outputs),actual_current368_installed=False)))
