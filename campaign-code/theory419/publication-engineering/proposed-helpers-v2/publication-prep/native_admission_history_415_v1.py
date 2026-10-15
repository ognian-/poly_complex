"""Explicit separately admitted RecorderPrincipal415 serialization.

Written rows and callable service rows remain nonnative. Only this fixed2/1
component may extend the existing Euler389 route; Source stays427/439.
"""
from copy import deepcopy
import re
from publication_io_v1 import read, pin, require

ENTRYPOINT='apoly/current_atlas_search_415.py'
POLICY='apoly/policy_bound_search_415.py'
IMPLEMENTATION='campaign-code/theory415/root/native-composition/component_v1.py'
CONFIG_KEY='native_recorder_principal_extension'
ENGINE_CONTRACT='c2d0112a1080a068fec16f567806e445751bebd6209b1c0e2127b45595b2efa3'
RULE_BINDINGS=(
 ('literal-recorder-product415',('BinaryProductRequest415',),'RecordedIntegerProduct415','recorded_product','t415-literal-seven-rule-binary-product'),
 ('recorded-principal-power415',('RecordedIntegerProduct415','PrincipalRelation60Seed415'),'PrincipalPower60_415','principal_power','t415-principal60-scalar-power-adapter'))
INTERFACE='Recorded-principal-power415'
RAWS=['BinaryProductRequest415','PrincipalRelation60Seed415']
REQUIRED_DEPENDENCIES={ENTRYPOINT,POLICY,IMPLEMENTATION,'apoly/current_atlas_search_389.py','apoly/theory261_search.py',
 'AGENTS.md','discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md',
 'campaign-code/theory415/integral-history/binary_multiplication_recorder_v1.py',
 'campaign-code/theory415/root/marking/principal_function_service_v1.py',
 'campaign-code/theory415/root/marking/extended-principal-functions-output-v1.json'}


def exact(ref,pin_fn,label):
 require(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact '+label+' pin required')
 require(type(ref['path'])is str and ref['path'] and not ref['path'].startswith('/') and '..'not in ref['path'].split('/'),'Literal '+label+' path required')
 require(type(ref['bytes'])is int and ref['bytes']>0 and type(ref['sha256'])is str and re.fullmatch('[0-9a-f]{64}',ref['sha256'])is not None,'Malformed '+label+' pin')
 require(pin_fn(ref['path'])==ref,'Changed '+label+': '+ref['path'])
 return ref


def validate_native(contract,read_fn=read,pin_fn=pin):
 counts=contract['new_native_rules'],contract['new_native_interfaces']
 require(all(type(n)is int and n>=0 for n in counts),'Native counts must be nonnegative integers')
 if counts==(0,0):
  require('native_composition_admission'not in contract,'Unused native admission cannot imply installation')
  return None
 require(counts==(2,1),'Only reviewed RecorderPrincipal4152/1 supported')
 reference=exact(contract.get('native_composition_admission'),pin_fn,'native admission')
 require(re.fullmatch(r'campaign-code/theory415/root/native-composition-admission-v[1-9][0-9]*\.json',reference['path'])is not None,'Wrong versioned native admission role')
 a=read_fn(reference['path'])
 require(a.get('schema')=='Theory415NativeCompositionAdmission-v1' and a.get('status')=='ADMITTED-NATIVE-COMPOSITION' and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root native admission required')
 require(type(a.get('automatic_promotions'))is int and a['automatic_promotions']==0,'Native promotion boundary')
 require(a.get('component')=='RecorderPrincipal415' and a.get('entrypoint')==ENTRYPOINT and a.get('component_entrypoint')==IMPLEMENTATION,'Exact native component/route required')
 require(a.get('rules')==[r[0]for r in RULE_BINDINGS] and a.get('interfaces')==[INTERFACE] and a.get('raw_types')==RAWS,'Native declarations differ')
 require(a.get('engine_contract_digest')==ENGINE_CONTRACT,'Native engine declaration contract changed')
 deps=a.get('dependencies');evidence=a.get('evidence')
 require(type(deps)is list and type(evidence)is list and evidence,'Explicit dependency and review arrays required')
 for ref in deps+evidence:exact(ref,pin_fn,'native dependency/review')
 paths=[r['path']for r in deps]
 require(len(paths)==len(set(paths)) and REQUIRED_DEPENDENCIES<=set(paths),'Native dependencies incomplete/duplicated')
 reviews=[a.get(k)for k in ('mathematical_review','runtime_review','public_router_review')]
 require(all(type(r)is dict and r in evidence for r in reviews) and len({r['path']for r in reviews})==3,'Distinct mathematics/runtime/public-router review roles required')
 return a


def native_counts_from_config(cfg,read_fn=read,pin_fn=pin):
 """Aggregate both exact active components; historical Euler union stays430/440."""
 source=cfg['runtime_revision']['native_rules'],cfg['runtime_revision']['native_interfaces']
 require(all(type(n)is int and n>=0 for n in source),'Source counts invalid')
 require(not {k for k in cfg if k.startswith('native_') and k.endswith('_extension')}-{CONFIG_KEY,'native_composition_extension'},'Unknown native component requires a reviewed aggregate adapter')
 specs={};rule_ids=set();interface_ids=set();totals=list(source)
 for key,component,count in [('native_composition_extension','Euler389',(3,1)),(CONFIG_KEY,'RecorderPrincipal415',(2,1))]:
  if key not in cfg:continue
  spec=cfg[key];require(type(spec)is dict and spec.get('component')==component,'Unknown native extension component')
  exact(spec.get('admission'),pin_fn,key+' admission');a=read_fn(spec['admission']['path'])
  require(a.get('root_adjudicated')is True and a.get('status')=='ADMITTED-NATIVE-COMPOSITION' and type(a.get('automatic_promotions'))is int and a['automatic_promotions']==0,'Unadmitted inherited native component')
  require(type(spec.get('automatic_promotions'))is int and spec['automatic_promotions']==0,'Extension promotion boundary')
  rules,interfaces=a.get('rules'),a.get('interfaces')
  require(type(rules)is list and type(interfaces)is list and (len(rules),len(interfaces))==count,'Component count differs')
  require(len(set(rules))==len(rules) and len(set(interfaces))==len(interfaces) and not rule_ids&set(rules) and not interface_ids&set(interfaces),'Duplicate component declaration identity')
  if key==CONFIG_KEY:validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=spec['admission']),read_fn,pin_fn)
  else:
   require(a.get('schema')=='Theory389NativeCompositionAdmission-v1' and a.get('entrypoint')=='apoly/current_atlas_search_389.py','Inherited Euler identity changed')
   for ref in a['dependencies']+a['evidence']:exact(ref,pin_fn,'inherited Euler dependency/review')
  for field,expected in [('new_native_rules',count[0]),('new_native_interfaces',count[1])]:
   if field in spec:require(type(spec[field])is int and spec[field]==expected,'Extension display count differs')
  specs[key]=deepcopy(spec);rule_ids.update(rules);interface_ids.update(interfaces);totals[0]+=count[0];totals[1]+=count[1]
 if CONFIG_KEY in specs:
  require('native_composition_extension'in specs and cfg['entrypoint']==ENTRYPOINT,'Recorder component must retain the inherited Euler route')
  for field,n in [('current_entrypoint_rule_union',totals[0]),('current_entrypoint_interface_union',totals[1])]:
   require(type(specs[CONFIG_KEY].get(field))is int and specs[CONFIG_KEY][field]==n,'Aggregate extension count differs')
  route=cfg['policy_bound_native_search']
  require(route['entrypoint']==POLICY and route['implementation']==pin_fn(POLICY) and route['qualified_entrypoint']==pin_fn(ENTRYPOINT),'Aggregate capture requires the exact415 policy/frontend route')
  require(route['current_policy']==pin_fn('AGENTS.md') and route['historical_policy']==pin_fn('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'),'Aggregate capture policy pins changed')
  require(type(route.get('automatic_promotions'))is int and route['automatic_promotions']==0 and (route['native_rules'],route['native_interfaces'])==source,'Aggregate capture policy authority/counts changed')
 elif 'native_composition_extension'in specs:require(cfg['entrypoint']=='apoly/current_atlas_search_389.py','Euler-only route changed')
 return dict(native_rules=source[0],native_interfaces=source[1],current_entrypoint_rule_union=totals[0],current_entrypoint_interface_union=totals[1],native_extensions=specs)


def native_declarations(contract,admission):
 if admission is None:
  require(contract['new_native_rules']==contract['new_native_interfaces']==0,'Missing admitted component')
  return [],[]
 reference=contract['native_composition_admission'];implementation=next(p for p in admission['dependencies']if p['path']==IMPLEMENTATION)
 common=dict(registration_campaign=415,component='RecorderPrincipal415',authority_class='root-admitted-native-composition',semantic_executable=True,native_source_port=False,automatic_promotions=0,root_admission=reference,evidence=admission['evidence'],raw_input_sorts=RAWS,cross_component_casts=0,intermediate_certificates_require_execution=True,engine_contract_digest=ENGINE_CONTRACT)
 rules=[]
 for name,inputs,output,callback,origin in RULE_BINDINGS:
  rules.append(dict(common,id='t415-native-rule-'+name,name=name,declaration_kind='native-rule',arity=len(inputs),input_sorts=list(inputs),output_sort=output,origin=origin,guards=['Actual binary source and seven-rule recorder execution; explicit primitive and checker budgets','Exact fixed60-divisor relation seed, scaled coefficient bound and pinned principal constructor','Only the two explicit raw receiver sorts; executed product certificates are never raw inputs'],native_binding=dict(entrypoint=ENTRYPOINT,component='RecorderPrincipal415',implementation=implementation,callback=callback,rule=name)))
 expansion={'rule':RULE_BINDINGS[1][0],'arguments':[{'rule':RULE_BINDINGS[0][0],'arguments':[{'slot':0}]},{'slot':1}]}
 interfaces=[dict(common,id='t415-native-interface-'+INTERFACE,name=INTERFACE,declaration_kind='native-interface',arity=2,input_sorts=RAWS,output_sort='PrincipalPower60_415',guards=['Two explicit raw occurrences; both constructors execute within checker budget','No general principal-function AST, relation-direction growth, Source cast or broad geometric promotion'],expansion=expansion,native_binding=dict(entrypoint=ENTRYPOINT,component='RecorderPrincipal415',implementation=implementation,interface=INTERFACE))]
 return rules,interfaces


def installed_configuration_counts(cfg,contract,admission,capture,read_fn=read,pin_fn=pin):
 require(cfg.get('native_composition_extension',{})==capture['native_composition_extension'],'Inherited Euler extension changed')
 require((cfg['runtime_revision']['native_rules'],cfg['runtime_revision']['native_interfaces'])==(capture['native_rules'],capture['native_interfaces']),'Source native counts changed')
 counts=native_counts_from_config(cfg,read_fn,pin_fn)
 expected=capture['current_entrypoint_rule_union']+contract['new_native_rules'],capture['current_entrypoint_interface_union']+contract['new_native_interfaces']
 require((counts['current_entrypoint_rule_union'],counts['current_entrypoint_interface_union'])==expected,'Aggregate native addition differs')
 if admission is None:require(cfg['entrypoint']==capture['current_entrypoint'],'Unadmitted entrypoint change')
 else:
  require(cfg[CONFIG_KEY]['admission']==contract['native_composition_admission'],'Installed component admission differs')
  route=cfg['policy_bound_native_search']
  require(route['entrypoint']==POLICY and route['implementation']==pin_fn(POLICY) and route['qualified_entrypoint']==pin_fn(ENTRYPOINT),'Installed policy/frontend exact pins differ')
  require(route['current_policy']==pin_fn('AGENTS.md') and route['historical_policy']==pin_fn('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'),'Installed policy guard changed')
  require(type(route['automatic_promotions'])is int and route['automatic_promotions']==0,'Installed policy authority changed')
  require((route['native_rules'],route['native_interfaces'])==(capture['native_rules'],capture['native_interfaces']),'Policy Source counts changed')
 return counts


def install_configuration(cfg,contract,admission,capture,read_fn=read,pin_fn=pin):
 validate_native(contract,read_fn,pin_fn)
 require(cfg['entrypoint']==capture['current_entrypoint'],'Opening router changed before installation')
 require(cfg.get('native_composition_extension',{})==capture['native_composition_extension'],'Inherited Euler extension changed')
 if admission is not None:
  require(CONFIG_KEY not in cfg,'Recorder component already present; duplicate installation')
  cfg['entrypoint']=ENTRYPOINT
  cfg[CONFIG_KEY]=dict(component='RecorderPrincipal415',admission=deepcopy(contract['native_composition_admission']),entrypoint=ENTRYPOINT,component_dispatch=True,new_native_rules=2,new_native_interfaces=1,current_entrypoint_rule_union=capture['current_entrypoint_rule_union']+2,current_entrypoint_interface_union=capture['current_entrypoint_interface_union']+1,rules=deepcopy(admission['rules']),interfaces=deepcopy(admission['interfaces']),raw_types=RAWS,engine_contract_digest=ENGINE_CONTRACT,cross_component_casts=0,replaces_source_owner=False,automatic_promotions=0)
  route=deepcopy(cfg['policy_bound_native_search']);route.update(entrypoint=POLICY,implementation=pin_fn(POLICY),qualified_entrypoint=pin_fn(ENTRYPOINT),prepare='python3 '+POLICY+' prepare --directory SIBLING_DIRECTORY --config theory415-search-current-v1.json',run='python3 '+POLICY+' run --directory SIBLING_DIRECTORY -- COMMAND')
  cfg['policy_bound_native_search']=route
  dependencies=cfg['reviewed_frontier']['operator_dependencies']
  for ref in [pin_fn(ENTRYPOINT),pin_fn(POLICY)]:
   require(not any(r['path']==ref['path'] and r!=ref for r in dependencies),'Conflicting installed operator pin')
   if ref not in dependencies:dependencies.append(ref)
 installed_configuration_counts(cfg,contract,admission,capture,read_fn,pin_fn)
 return cfg
