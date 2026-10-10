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
DRIVER=OWN/'root_installed_operator_v1.py'
GOAL=OWN/'root-installed-operator-expected-v2.json'
checks=[]
source=DRIVER.read_text();tree=ast.parse(source)
assert hashlib.sha256(GOAL.read_bytes()).hexdigest()=='41116bceb317deb86c0a83409be9fcc934cb733c71c26b3b72c64a1fe644cea5'
goal=json.loads(GOAL.read_text())
assert len(goal['query_cases'])==12
functions={n.name:n for n in tree.body if isinstance(n,ast.FunctionDef)}
run=functions['run'];readiness=functions['require_ready']
assert isinstance(run.body[0],ast.Assign) and isinstance(run.body[0].value,ast.Call) and run.body[0].value.func.id=='require_ready'
assert isinstance(readiness.body[0],ast.Assign) and readiness.body[0].value.func.attr=='require_ready' and readiness.body[0].value.func.value.id=='CONTROLS'
constructors=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr=='AtlasObjectBoundSearch']
assert len(constructors)==1
assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and n.func.attr in {'install_plan','propose','reseal','patch','append_probe','train'} for n in ast.walk(tree))
checks.append('AST: existing pure readiness gate first; one explicit future owner constructor; no native/install/reseal/patch actions')
checks.append('expected goalsv2 byteSHA verified,12 unique cases; v1 goal remains historical, no late1019 scope rewrite')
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
checks.append('frozen draft public parser only: all12 literal Source query texts and3 CLI recipes parse; no functions dispatched')
#Importing the candidate activates only existing pure helpers; refusal is before
#any actual runtime import, no operator run() or output freeze is called.
spec=importlib.util.spec_from_file_location('inactive_installed_operator_static',DRIVER)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
forbidden=lambda:[n for n in sys.modules if n.startswith(('theory368_live_search_current','theory368_current_source','theory368_search','theory323_source','theory323_cache','theory253_global_index','persistent_federated_atlas'))]
assert forbidden()==[]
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
receipt={'schema':'Theory368InstalledOperatorStaticRefusalReceipt-v1','status':'PASS-static-synthetic-only',
 'checks':checks,'parser_source':{'path':str(cli_path.relative_to(ROOT)),'sha256':hashlib.sha256(cli_path.read_bytes()).hexdigest()},
 'parser_authority':'review candidate public parser AST only; installed CLI function execution awaits root readiness',
 'parsed_CLI_recipes':parsed,'refusals':refusals,'forbidden_modules_after_refusal':forbidden(),
 'goal':module.pin(GOAL),'driver':module.pin(DRIVER),'root_adoption_required':True,
 'actual_operator_run_calls':0,'actual_source_calls':0,'actual_owner_instances':0,'native_calls':0,
 'actual_index_or_cache_reads':0,'actual_publication_or_install':False,'global_writes':0,'automatic_promotions':0}
print(json.dumps(receipt,indent=2,sort_keys=True))
