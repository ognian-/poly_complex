"""Bounded software-only review of the new source/cache and staged metadata.

No atlas admission, no constructor replay, no service activation. Synthetic
source initialization checks are justified by the changed cache adapter.
"""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import tempfile
from unittest.mock import MagicMock, patch

import theory323_source as old
import theory361_source as new
from theory267_retrieval import DeterministicTextIndex

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
STAGE=ROOT/'campaign-code/theory361/search-prep/staged-v2'


def digest(path): return sha256(path.read_bytes()).hexdigest()


def constructor_tree(path):
    tree=ast.parse(path.read_text())
    cls=next(node for node in tree.body if isinstance(node, ast.ClassDef))
    node=next(node for node in cls.body if isinstance(node, ast.FunctionDef) and node.name=='__init__')
    return deepcopy(node)


checks={}
checks['query_identity']=new.DirectQuestionSearch.query is old.DirectQuestionSearch.query
checks['close_identity']=new.DirectQuestionSearch.close is old.DirectQuestionSearch.close
checks['metadata_generator_identity']=new.metadata_rows is old.metadata_rows
checks['reviewed_generator_identity']=new.reviewed_rows is old.reviewed_rows
checks['annotation_identity']=new.annotate is old.annotate
checks['lexical_index_identity']=new.DeterministicTextIndex is old.DeterministicTextIndex is DeterministicTextIndex

new_tree=constructor_tree(ROOT/'apoly/theory361_source.py')
old_tree=constructor_tree(ROOT/'apoly/theory323_source.py')
new_tree.args=deepcopy(old_tree.args)
for node in ast.walk(new_tree):
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id=='ManagedGlobalMechanismIndex':
        node.keywords=[kw for kw in node.keywords if kw.arg!='cache_dir']
    if isinstance(node, ast.Tuple):
        node.elts=[item for item in node.elts if not (isinstance(item,ast.Constant) and item.value=='apoly/theory361_source.py')]
checks['constructor_ast_equal_after_exact_declared_cache_and_own_code_pin_changes']=ast.dump(new_tree)==ast.dump(old_tree)

def fixture_root():
    handle=tempfile.TemporaryDirectory(prefix='t361-source-hostile-')
    root=Path(handle.name)
    config={'atlas':'atlas.json','grammar':'grammar.json','coordinates':'coordinates.json','registry':'reviewed.gz'}
    for name in (*config.values(),*old.ANNOTATION_PATHS,'coordinates.jsonl'):
        (root/name).write_text(json.dumps({'jsonl':'coordinates.jsonl','bindings':[]}))
    for name in ('apoly/theory323_source.py','apoly/theory323_source_index.py','apoly/theory323_cache.py','apoly/theory361_source.py'):
        (root/name).parent.mkdir(parents=True,exist_ok=True)
        (root/name).write_text('synthetic controlled pin\n')
    return handle,root,config


def changed_input_receipt(annotation=False):
    handle,root,config=fixture_root()
    with handle:
        index=MagicMock()
        lowerer=MagicMock();lowerer.pins={}
        owned=root/'owned-cache'
        def change(*args,**kwargs):
            if not annotation: (root/'grammar.json').write_text('{"changed":true}')
            return index
        def change_annotation(*args):
            if annotation: (root/old.ANNOTATION_PATHS[2]).write_text('{"changed":true}')
        with patch.object(new,'ROOT',root),patch.object(new,'ManagedGlobalMechanismIndex',side_effect=change) as constructor,patch.object(new,'QuestionLowerer',return_value=lowerer),patch.object(new,'metadata_rows',return_value=()),patch.object(new,'reviewed_rows',return_value=()),patch.object(new,'annotate',side_effect=change_annotation):
            try:
                new.DirectQuestionSearch(config,cache_dir=owned)
            except ValueError as error:
                message=str(error)
            else: raise AssertionError('changed source was accepted')
        assert index.atlas.connection.close.call_count==1
        assert constructor.call_args.kwargs['cache_dir']==owned
        return {'rejected':True,'reason':message,'lease_closed_once':True,'explicit_cache_path_forwarded':True}


hostiles={'configured_input_changed_during_initialization':changed_input_receipt(),
          'annotation_changed_during_initialization':changed_input_receipt(True)}

manifest=json.loads((STAGE/'adjudication/theory361/manifest.json').read_text())
records=(STAGE/'adjudication/theory361/records.jsonl').read_bytes()
parent=json.loads((ROOT/manifest['parent_manifest']['path']).read_text())
old_records=(ROOT/parent['records']['path']).read_bytes()
rows=[json.loads(line) for line in records.splitlines()]
profiles=json.loads((STAGE/'campaign-code/theory361/native-profiles.json').read_text())['profiles']
checks.update(registry_record_count=len(rows)==80,
              inherited_registry_rows=len(old_records.splitlines())==69,
              byte_exact_inherited_registry_prefix=records.startswith(old_records),
              inherited_prefix_length_matches=manifest['inherited_prefix_bytes']==len(old_records),
              inherited_prefix_sha_matches=manifest['inherited_prefix_sha256']==sha256(old_records).hexdigest(),
              root_and_strict_zero_registry=all(r.get('adjudicated_by')=='root' and type(r.get('automatic_promotions')) is int and r['automatic_promotions']==0 for r in rows),
              profile_count=len(profiles)==11)
goals=[]
for row in profiles:
    ref=row['native_binding']
    goal=json.loads((STAGE/ref['goal_path']).read_text())
    checks['goal_output_sort_'+ref['profile']]=goal['output_type']==ref['output_sort']
    checks['goal_status_convention_'+ref['profile']]=goal['accepted_statuses']==['constructed','obstructed']
    goals.append({'profile':ref['profile'],'accepted_statuses':goal['accepted_statuses'],'positive_construction_executed':False})

receipt_path=STAGE/'campaign-code/theory361/search-staging-receipt.json'
receipt=json.loads(receipt_path.read_text())
checks['every_staging_receipt_digest_matches']=all(digest(STAGE/ref['path'])==ref['sha256'] for ref in receipt['files'])
assert all(checks.values()),checks
paths=['apoly/theory323_source.py','apoly/theory361_source.py','apoly/theory323_source_index.py','apoly/theory323_cache.py']
result={'schema':'Theory361RuntimeSkepticPreactivation-v1','authority':'advisory software/metadata review only; no mathematical admission',
        'automatic_promotions':0,'actual_service_activation':False,'checks':checks,'synthetic_hostiles':hostiles,'goals':goals,
        'staging_receipt':{'path':str(receipt_path.relative_to(ROOT)),'sha256':digest(receipt_path)},
        'code_pins':[{'path':name,'sha256':digest(ROOT/name)} for name in paths],
        'bounds':['No real source index or native profile executed here.','AST equivalence and callable identity preserve source semantics; full current-data pin coverage awaits installed dependency manifest.','Constructed+obstructed goal convention is not evidence that a positive fixture constructed; activation checks must inspect actual statuses.']}
(OUT/'preactivation-receipt-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'checks':len(checks),'all_passed':True,'hostiles':len(hostiles),'automatic_promotions':0},sort_keys=True))
