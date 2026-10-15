"""Separate 417 principal-product component with unchanged 389, 415 and 416 history.

This module serializes an explicit root admission. Candidate runtime evidence
alone cannot install a component. Source remains 427/439; the inherited union
is reconstructed from the byte-identical historical validator.
"""
from copy import deepcopy
import re
from publication_io_v1 import read,pin,require
import native_admission_history_416_v1 as historical
from native_admission_history_416_v1 import exact

ENTRYPOINT='apoly/current_atlas_search_417.py'
POLICY='apoly/policy_bound_search_417.py'
IMPLEMENTATION='campaign-code/theory417/root/native-composition/component_v1.py'
CANDIDATE_IMPLEMENTATION='campaign-code/theory417/runtime/native_component_v1.py'
CONFIG_KEY='native_principal_product_extension'
COMPONENT='PrincipalProduct417'
ENGINE_CONTRACT='5f728bcd80be5cdfd57720d044e17e35590ca355b4e64fa8d989baaa4289c7b6'
RULE_BINDINGS=(
 ('construct-full174-function417',('PrincipalRelation174_417',),'ConstructedFunction174_417','construct_function','t417-full174-actual-rational-function'),
 ('pullback-original-fixed-factor417',('ConstructedFunction174_417','OriginalFixedFactor417'),'OriginalProductPullback417','pullback_function','t417-flat-pullback-original-fixed-product'))
INTERFACE='Principal174-original-product417'
RAWS=['PrincipalRelation174_417','OriginalFixedFactor417']
INHERITED_KEYS=('native_composition_extension','native_recorder_principal_extension','native_recorder_continuation_extension')
REQUIRED_DEPENDENCIES={ENTRYPOINT,POLICY,IMPLEMENTATION,CANDIDATE_IMPLEMENTATION,
 'apoly/current_atlas_search_416.py','apoly/policy_bound_search_416.py',
 'apoly/current_atlas_search_415.py','apoly/policy_bound_search_415.py',
 'apoly/current_atlas_search_389.py','apoly/theory261_search.py',
 'AGENTS.md','discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md',
 'campaign-code/theory417/runtime/current_atlas_search_417.py',
 'campaign-code/theory417/runtime/common417_v1.py',
 'campaign-code/theory417/runtime/principal174-dependencies-v1.json',
 'campaign-code/theory417/runtime/product312-dependencies-v1.json',
 'campaign-code/theory417/root/marking/catalog_principal174_v2.py',
 'campaign-code/theory417/root/marking/principal174-compilation-v1.json',
 'campaign-code/theory417/root/marking/product312-compilation-v1.json'}


def validate_native(contract,read_fn=read,pin_fn=pin):
 counts=contract['new_native_rules'],contract['new_native_interfaces']
 require(all(type(n)is int and n>=0 for n in counts),'Native counts must be nonnegative integers')
 if counts==(0,0):
  require('native_composition_admission'not in contract,'Unused native admission cannot imply installation')
  return None
 require(counts==(2,1),'Only explicit reviewed principal-product417 2/1 supported')
 ref=exact(contract.get('native_composition_admission'),pin_fn,'417 native admission')
 require(re.fullmatch(r'campaign-code/theory417/root/native-composition-admission-v[1-9][0-9]*\.json',ref['path'])is not None,'Wrong current native admission role')
 a=read_fn(ref['path'])
 require(a.get('schema')=='Theory417NativeCompositionAdmission-v1' and a.get('status')=='ADMITTED-NATIVE-COMPOSITION' and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root','Explicit root417 native admission required')
 require(type(a.get('automatic_promotions'))is int and a['automatic_promotions']==0,'Native promotion boundary')
 require(a.get('component')==COMPONENT and a.get('entrypoint')==ENTRYPOINT and a.get('component_entrypoint')==IMPLEMENTATION,'Exact417 component/route required')
 require(a.get('rules')==[r[0]for r in RULE_BINDINGS] and a.get('interfaces')==[INTERFACE] and a.get('raw_types')==RAWS,'Native declarations differ')
 require(a.get('engine_contract_digest')==ENGINE_CONTRACT,'417 engine contract changed')
 deps=a.get('dependencies');evidence=a.get('evidence')
 require(type(deps)is list and type(evidence)is list and evidence,'Explicit dependency/review arrays required')
 for item in deps+evidence:exact(item,pin_fn,'native dependency/review')
 paths=[x['path']for x in deps]
 require(len(paths)==len(set(paths)) and REQUIRED_DEPENDENCIES<=set(paths),'417 dependencies incomplete/duplicated')
 reviews=[a.get(k)for k in ('mathematical_review','runtime_review','public_router_review')]
 require(all(type(x)is dict and x in evidence for x in reviews) and len({x['path']for x in reviews})==3,'Distinct mathematics/runtime/router review roles required')
 # Exact code adoption is required; moving __file__ changes dependency pins,
 # not the candidate component's rule semantics or engine contract.
 require(all(pin_fn(IMPLEMENTATION)[k]==pin_fn(CANDIDATE_IMPLEMENTATION)[k]for k in ('bytes','sha256')),'Root component must preserve the reviewed candidate code exactly')
 return a


def inherited_projection(cfg,pin_fn):
 view=deepcopy(cfg);view.pop(CONFIG_KEY,None)
 view['entrypoint']=historical.ENTRYPOINT
 route=deepcopy(view['policy_bound_native_search'])
 route.update(entrypoint=historical.POLICY,implementation=pin_fn(historical.POLICY),qualified_entrypoint=pin_fn(historical.ENTRYPOINT))
 view['policy_bound_native_search']=route
 return view


def check_current_route(cfg,source,pin_fn):
 require(cfg['entrypoint']==ENTRYPOINT,'417 component requires explicit current frontend')
 route=cfg['policy_bound_native_search']
 require(route['entrypoint']==POLICY and route['implementation']==pin_fn(POLICY) and route['qualified_entrypoint']==pin_fn(ENTRYPOINT),'Exact417 policy/frontend route required')
 require(route['current_policy']==pin_fn('AGENTS.md') and route['historical_policy']==pin_fn('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'),'417 policy pins changed')
 require(type(route.get('automatic_promotions'))is int and route['automatic_promotions']==0 and (route['native_rules'],route['native_interfaces'])==source,'417 policy authority/Source counts changed')


def native_counts_from_config(cfg,read_fn=read,pin_fn=pin):
 if CONFIG_KEY not in cfg:return historical.native_counts_from_config(cfg,read_fn,pin_fn)
 require(not {k for k in cfg if k.startswith('native_') and k.endswith('_extension')}-set(INHERITED_KEYS)-{CONFIG_KEY},'Unknown native component requires reviewed adapter')
 require(all(k in cfg for k in INHERITED_KEYS),'417 component must preserve all three inherited components')
 inherited=historical.native_counts_from_config(inherited_projection(cfg,pin_fn),read_fn,pin_fn)
 spec=cfg[CONFIG_KEY]
 require(type(spec)is dict and spec.get('component')==COMPONENT,'Wrong417 extension identity')
 a=validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=spec.get('admission')),read_fn,pin_fn)
 require(type(spec.get('automatic_promotions'))is int and spec['automatic_promotions']==0 and spec.get('cross_component_casts')==0 and spec.get('replaces_source_owner')is False,'417 extension authority differs')
 require(spec.get('rules')==a['rules'] and spec.get('interfaces')==a['interfaces'] and spec.get('raw_types')==RAWS and spec.get('engine_contract_digest')==ENGINE_CONTRACT,'417 extension declaration differs')
 for field,n in [('new_native_rules',2),('new_native_interfaces',1),('current_entrypoint_rule_union',inherited['current_entrypoint_rule_union']+2),('current_entrypoint_interface_union',inherited['current_entrypoint_interface_union']+1)]:
  require(type(spec.get(field))is int and spec[field]==n,'417 aggregate count differs: '+field)
 for key in INHERITED_KEYS:
  prior=read_fn(cfg[key]['admission']['path'])
  require(not set(a['rules'])&set(prior['rules']) and not set(a['interfaces'])&set(prior['interfaces']),'Duplicate historical native identity')
 check_current_route(cfg,(inherited['native_rules'],inherited['native_interfaces']),pin_fn)
 extensions=dict(inherited['native_extensions']);extensions[CONFIG_KEY]=deepcopy(spec)
 return dict(inherited,native_extensions=extensions,current_entrypoint_rule_union=spec['current_entrypoint_rule_union'],current_entrypoint_interface_union=spec['current_entrypoint_interface_union'])


def native_declarations(contract,admission):
 if admission is None:
  require(contract['new_native_rules']==contract['new_native_interfaces']==0,'Missing admitted component');return [],[]
 implementation=next(x for x in admission['dependencies']if x['path']==IMPLEMENTATION)
 common=dict(registration_campaign=417,component=COMPONENT,authority_class='root-admitted-native-composition',semantic_executable=True,native_source_port=False,automatic_promotions=0,root_admission=contract['native_composition_admission'],evidence=admission['evidence'],raw_input_sorts=RAWS,cross_component_casts=0,intermediate_certificates_require_execution=True,engine_contract_digest=ENGINE_CONTRACT)
 guards=['Full192 retained-place integral divisor and exact fixed K3 receiver; full174 integer kernel and actual rational-function DAG construction',
 'Original fixed S×Fj with exact factor ideal; all last18 divisor coefficients vanish before the original352-support pullback',
 'Only raw divisor/fixed-factor sorts; no caller-supplied constructed function, cross-component cast, or general AST/program interpreter',
 'Separate callback, matrix multiply-add, dependency-check and geometric-pullback costs; pre/post live snapshots do not certify atomicity or permanent ABA rejection']
 rules=[dict(common,id='t417-native-rule-'+name,name=name,declaration_kind='native-rule',arity=len(inputs),input_sorts=list(inputs),output_sort=output,origin=origin,guards=guards,native_binding=dict(entrypoint=ENTRYPOINT,component=COMPONENT,implementation=implementation,callback=callback,rule=name))for name,inputs,output,callback,origin in RULE_BINDINGS]
 expansion={'rule':RULE_BINDINGS[1][0],'arguments':[{'rule':RULE_BINDINGS[0][0],'arguments':[{'slot':0}]},{'slot':1}]}
 interfaces=[dict(common,id='t417-native-interface-'+INTERFACE,name=INTERFACE,declaration_kind='native-interface',arity=2,input_sorts=RAWS,output_sort='OriginalProductPullback417',guards=guards,expansion=expansion,native_binding=dict(entrypoint=ENTRYPOINT,component=COMPONENT,implementation=implementation,interface=INTERFACE))]
 return rules,interfaces


def installed_configuration_counts(cfg,contract,admission,capture,read_fn=read,pin_fn=pin):
 for key in INHERITED_KEYS:require(cfg.get(key)==capture['native_extensions'].get(key),'Inherited component metadata changed: '+key)
 require((cfg['runtime_revision']['native_rules'],cfg['runtime_revision']['native_interfaces'])==(capture['native_rules'],capture['native_interfaces']),'Source native counts changed')
 result=native_counts_from_config(cfg,read_fn,pin_fn)
 require((result['current_entrypoint_rule_union'],result['current_entrypoint_interface_union'])==(capture['current_entrypoint_rule_union']+contract['new_native_rules'],capture['current_entrypoint_interface_union']+contract['new_native_interfaces']),'Current native addition differs')
 if admission is None:require(cfg['entrypoint']==capture['current_entrypoint'] and CONFIG_KEY not in cfg,'Unadmitted417 component or route')
 else:require(cfg[CONFIG_KEY]['admission']==contract['native_composition_admission'],'Installed417 admission differs')
 return result


def install_configuration(cfg,contract,admission,capture,read_fn=read,pin_fn=pin):
 require(validate_native(contract,read_fn,pin_fn)==admission,'Native serialization input differs')
 require(cfg['entrypoint']==capture['current_entrypoint'],'Opening route changed before installation')
 for key in INHERITED_KEYS:require(cfg.get(key)==capture['native_extensions'].get(key),'Inherited component changed before installation')
 if admission is not None:
  require(CONFIG_KEY not in cfg,'Duplicate417 installation')
  cfg['entrypoint']=ENTRYPOINT
  cfg[CONFIG_KEY]=dict(component=COMPONENT,admission=deepcopy(contract['native_composition_admission']),entrypoint=ENTRYPOINT,component_dispatch=True,new_native_rules=2,new_native_interfaces=1,current_entrypoint_rule_union=capture['current_entrypoint_rule_union']+2,current_entrypoint_interface_union=capture['current_entrypoint_interface_union']+1,rules=deepcopy(admission['rules']),interfaces=deepcopy(admission['interfaces']),raw_types=RAWS,engine_contract_digest=ENGINE_CONTRACT,cross_component_casts=0,replaces_source_owner=False,automatic_promotions=0)
  route=deepcopy(cfg['policy_bound_native_search']);route.update(entrypoint=POLICY,implementation=pin_fn(POLICY),qualified_entrypoint=pin_fn(ENTRYPOINT),prepare='python3 '+POLICY+' prepare --directory SIBLING_DIRECTORY --config theory417-search-current-v1.json',run='python3 '+POLICY+' run --directory SIBLING_DIRECTORY -- COMMAND')
  cfg['policy_bound_native_search']=route
  dependencies=cfg['reviewed_frontier']['operator_dependencies']
  for ref in [pin_fn(ENTRYPOINT),pin_fn(POLICY)]:
   require(not any(x['path']==ref['path'] and x!=ref for x in dependencies),'Conflicting operator pin')
   if ref not in dependencies:dependencies.append(ref)
 installed_configuration_counts(cfg,contract,admission,capture,read_fn,pin_fn)
 return cfg
