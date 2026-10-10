#!/usr/bin/env python3
"""Static/synthetic parser and missing-ready refusal checks only; no owner run."""
import argparse
import ast
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode=True
OWN=Path(__file__).resolve().parent
ROOT=OWN.parents[2]
DRIVER=OWN/'root_installed_operator_v2.py'
GOAL=OWN/'root-installed-operator-expected-v3.json'
checks=[]
source=DRIVER.read_text();tree=ast.parse(source)
assert hashlib.sha256(GOAL.read_bytes()).hexdigest()=='3a33bd6e480212fa506699c441f26c7a0c74c51df0a60188be937feb014b287d'
goal=json.loads(GOAL.read_text())
assert len(goal['query_cases'])==15
functions={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
run=functions['run'];readiness=functions['require_ready']
assert isinstance(run.body[0],ast.Assign) and isinstance(run.body[0].value,ast.Call) and run.body[0].value.func.id=='require_ready'
assert isinstance(readiness.body[0],ast.Assign) and readiness.body[0].value.func.attr=='require_ready' and readiness.body[0].value.func.value.id=='CONTROLS'
constructors=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='AtlasObjectBoundSearch']
assert len(constructors)==1
assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'install_plan','propose','reseal','patch','append_probe','train'} for n in ast.walk(tree))
checks.append('AST: existing pure readiness gate first; one explicit future owner constructor; no native/install/reseal/patch actions')
checks.append('expected goalsv3 byteSHA verified,15 unique cases; original12 exact prefix retained and old evidence unchanged')
#Execute just the frozen review candidate parser definition, not its module.
cli_path=OWN/'runtime-review-fixed-cli-v1.py'
cli_tree=ast.parse(cli_path.read_text())
parser_node=next(n for n in cli_tree.body if isinstance(n,ast.FunctionDef) and n.name=='parser')
assert not any(isinstance(n,(ast.Import,ast.ImportFrom)) for n in ast.walk(parser_node))
ns={'argparse':argparse,'ROOT':ROOT,'__doc__':'synthetic public parser syntax check'}
exec(compile(ast.Module(body=[parser_node],type_ignores=[]),'<frozen-public-parser-definition-only>','exec'),ns)
parsed=[]
for command,options in [('coordinates',['--id',goal['coordinate_recipe']['id']]),('grammar',['--name',goal['grammar_recipe']['name']]),('info',[])]:
    args=ns['parser']().parse_args(['--config',str(ROOT/goal['explicit_configuration']),command,*options])
    assert args.command==command and args.config==str(ROOT/goal['explicit_configuration'])
    parsed.append({'command':command,'namespace':vars(args)})
for case in goal['query_cases']:
    args=ns['parser']().parse_args(['--config',str(ROOT/goal['explicit_configuration']),'query',case['question']])
    assert args.question==case['question'] and args.limit==4
checks.append('frozen draft public parser only: all15 literal Source query texts and3 CLI recipes parse; no functions dispatched')
#Importing the candidate activates only existing pure helpers; refusal is before
#any actual runtime import, no operator run() or output freeze is called.
spec=importlib.util.spec_from_file_location('inactive_installed_operator_static',DRIVER)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
forbidden=lambda:[n for n in sys.modules if n.startswith(('theory368_live_search_current','theory368_current_source','theory368_search','theory323_source','theory323_cache','theory253_global_index','persistent_federated_atlas'))]
assert forbidden()==[]
#Direct actual expected schema admission, covering v1's concrete stale-schema bug.
module.validate_goal_schema(goal)
wrong_goal=dict(goal,schema='Theory368IndependentInstalledOperatorGoals-v2')
try: module.validate_goal_schema(wrong_goal)
except ValueError: pass
else: raise AssertionError('Stale-v2 schema passed goal-v3 checker')
previous=json.loads((OWN/'root-installed-operator-expected-v2.json').read_text())
assert goal['query_cases'][:12]==previous['query_cases'] and len(goal['query_cases'])==goal['query_case_count']==15
checks.append('actual expected-v3 passes production schema gate; stale-v2 schema rejects; all original12 cases are exact prefix')
#Run the candidate checker AST on SYNTHETIC owner-shaped inputs. No real
#Source/index/owner class is loaded or constructed. The synthetic full-record
#resolver is an explicit test namespace, not a patch to COMMON/live owner.
from copy import deepcopy
from types import SimpleNamespace
checker_ns={'require':module.require,'pin':module.pin,'ROOT':ROOT,
            'COMMON':SimpleNamespace(verify_record=lambda ref:deepcopy(ref['SYNTHETIC_full_question']))}
exec(compile(ast.Module(body=[functions['check_result']],type_ignores=[]),'<candidate-checker-AST-synthetic-inputs-only>','exec'),checker_ns)
checker=checker_ns['check_result']
late_descriptor=json.loads((ROOT/goal['late_descriptor']['path']).read_text())
late_cases=goal['query_cases'][12:]
source_ref={'path':str(Path(__file__).resolve().relative_to(ROOT)),
            'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

def packet(case):
    original=next(deepcopy(q) for q in late_descriptor['questions'] if q['id']==case['expected_question_id'])
    qid=original['id']; metadata={}
    rows=[]
    for rank in range(1,6):
        rid=qid if rank==5 else 'synthetic-earlier-'+str(rank)
        record={'id':rid,'collection':'nodes','text':'synthetic metadata fixture','source':deepcopy(source_ref)}
        metadata[rid]=record
        rows.append({'source_record':deepcopy(record),'lexical':{'raw_rank':rank,'score_sum':6-rank,
                    'normalized_score':6-rank},'display_family_id':'synthetic-family-'+str(rank),
                    'reviewed_family_reference':None,'family_is_mathematical_equivalence':False,'automatic_promotions':0})
    ref={'manifest':{'path':'SYNTHETIC/uninstalled-backlog','sha256':'0'*64},
         'SYNTHETIC_full_question':original}
    payload={'id':qid,'authority_class':'pending-research-question','semantic_executable':False,'executor':None,
             'full_parent_closed':False,'automatic_promotions':0,'full_question':ref,'evidence':ref['manifest'],
             'root_admission':deepcopy(goal['late_question_admission']),
             'guards':[k+': '+v for k,v in sorted(original['guards'].items())]}
    def handle(rid):
        assert rid==qid
        return rid
    def load(rid):
        assert rid==qid
        return payload
    index=SimpleNamespace(rows=metadata)
    owner=SimpleNamespace(_eager=SimpleNamespace(metadata=index,
        global_index=SimpleNamespace(handle=handle,load=load)),
        source=SimpleNamespace(family_portfolio=SimpleNamespace(index=index,_index_digest='SYNTHETIC-family-seal')))
    result={'continuation_authority_boundary':{'native_rules':427,'native_interfaces':439,
        'new_native_rules':0,'new_native_interfaces':0,'automatic_promotions':0,'native_input_inferred':False},
        'reviewed_metadata_families':{'full_scored_metadata':rows,'selection_trace':[{'id':r['source_record']['id']} for r in rows],
            'visibility':{'eligible_raw_count':5},'source_index_digest':'SYNTHETIC-family-seal',
            'display_groups':{r['display_family_id']:[r['source_record']['id']] for r in rows},
            'discovery_portfolio':deepcopy(rows[:4]),'policy':{'preserve_top1':True}},
        'reviewed_portable_native_contracts':{'full_contract_inventory':{'contracts':[{} for _ in range(76)]},
            'semantic_execution':False,'written_recipes_are_native_ports':False},
        'retained_supplemental_question_context':{'questions':[]}}
    return result,owner,payload

late_controls=[]
for case in late_cases:
    result,owner,payload=packet(case)
    out=checker(case,result,owner,{})
    assert out['late_exact_id_in_full_pool']==case['expected_question_id'] and out['late_raw_rank']==5
    assert out['late_displayed_under_cap4'] is False and out['family_cap4_and_top1_preserved'] is True
    assert out['source_supplemental_attachment'] is False
    late_controls.append({'id':case['expected_question_id'],'positive_rank':5,'displayed':False})

def reject(label,mutate):
    case=late_cases[0]; result,owner,payload=packet(case)
    mutate(result,owner,payload)
    try: checker(case,result,owner,{})
    except ValueError as exc: late_controls.append({'hostile':label,'rejected':str(exc)})
    else: raise AssertionError('Synthetic hostile passed: '+label)

reject('late source supplemental attachment',lambda r,o,p:r['retained_supplemental_question_context']['questions'].append({'id':p['id']}))
reject('promoted physical payload',lambda r,o,p:p.__setitem__('authority_class','proved'))
reject('changed top1/cap',lambda r,o,p:r['reviewed_metadata_families']['discovery_portfolio'].reverse())
def replace_late_id(result,owner,payload):
    pool=result['reviewed_metadata_families'];row=pool['full_scored_metadata'][-1]
    old=row['source_record']['id'];new='SYNTHETIC-not-the-required-late-id'
    row['source_record']['id']=new
    pool['selection_trace'][-1]['id']=new
    pool['display_groups'][row['display_family_id']]=[new]
    owner._eager.metadata.rows.pop(old)
    owner._eager.metadata.rows[new]=deepcopy(row['source_record'])
reject('coherent full pool missing required late ID',replace_late_id)
checks.append('all3 actual frozen late IDs accepted in synthetic full rank5 pools outside cap4; supplement attachment/promoted payload/changed top1/wrong ID reject')
refusals=[]
with tempfile.TemporaryDirectory(prefix='t368-operator-static-',dir='/tmp') as temporary:
    missing=Path(temporary)/'missing-ready.json'
    try: module.require_ready(missing)
    except FileNotFoundError as exc: refusals.append({'kind':'missing-ready','error_type':type(exc).__name__})
    else: raise AssertionError('Missing readiness passed')
    invalid=Path(temporary)/'invalid-ready.json'
    invalid.write_text(json.dumps({'authorized_by':'synthetic-not-root','root_ready':False,'automatic_promotions':0}))
    try: module.require_ready(invalid)
    except ValueError as exc: refusals.append({'kind':'synthetic-root-not-ready','error_type':type(exc).__name__,'message':str(exc)})
    else: raise AssertionError('Invalid synthetic readiness passed')
assert forbidden()==[]
assert not any(module.OUTPUT.iterdir())
checks.append('actual missing/invalid readiness refusal invokes only existing pure controls; no Source/backend/index import and output route remains empty')
receipt={'schema':'Theory368InstalledOperatorStaticRefusalReceipt-v2','status':'PASS-static-synthetic-only',
 'checks':checks,'parser_source':{'path':str(cli_path.relative_to(ROOT)),'sha256':hashlib.sha256(cli_path.read_bytes()).hexdigest()},
 'parser_authority':'review candidate public parser AST only; installed CLI function execution awaits root readiness',
 'parsed_CLI_recipes':parsed,'schema_positive_control':'actual expected-v3 passes production validate_goal_schema; no positive readiness',
 'late_metadata_checker_controls':late_controls,'synthetic_checker_authority':'candidate checker AST and fake owner-shaped records only; no Source/index class instantiated',
 'refusals':refusals,'forbidden_modules_after_refusal':forbidden(),
 'goal':module.pin(GOAL),'driver':module.pin(DRIVER),'root_adoption_required':True,
 'actual_operator_run_calls':0,'actual_source_calls':0,'actual_owner_instances':0,'native_calls':0,
 'actual_index_or_cache_reads':0,'actual_publication_or_install':False,'global_writes':0,'automatic_promotions':0}
print(json.dumps(receipt,indent=2,sort_keys=True))
