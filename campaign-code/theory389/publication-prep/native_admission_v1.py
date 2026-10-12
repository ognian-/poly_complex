"""Serialize a separately admitted component; no root decision is inferred.

The inherited Source backend and its native data retain their exact versions.
These declarations describe component dispatch at the current entrypoint.
"""
from copy import deepcopy
from publication_io_v1 import read, pin, require
from root_contract_v1 import contract_input_path

ENTRYPOINT='apoly/current_atlas_search_389.py'
IMPLEMENTATION='apoly/theory389_interval_native.py'
RULE_BINDINGS=(
    ('shared-Euler-factors388','EulerRequest388','SharedEulerFactors388','prepare','t388-interval-exact-guard'),
    ('shared-Euler-Beta388','SharedEulerFactors388','BetaInterval388','beta','t388-Euler-bound'),
    ('interval-final-reciprocal388','BetaInterval388','DirichletInterval388','reciprocal','t388-positive-reciprocal'))
INTERFACE='Euler-normalization388'
REQUIRED_DEPENDENCIES={ENTRYPOINT,IMPLEMENTATION,
    'campaign-code/theory388/analytic/interval_lowering_v1.py',
    'campaign-code/theory388/analytic/common_v1.py','apoly/theory261_search.py',
    'apoly/theory258_constructors.py','apoly/theory260_equipment.py'}

def validate_native(contract):
    counts=contract['new_native_rules'],contract['new_native_interfaces']
    require(all(type(n)is int and n>=0 for n in counts),'Native counts must be nonnegative integers')
    if counts==(0,0):
        require('native_composition_admission' not in contract,'Unused native admission cannot imply installation')
        return None
    require(counts==(len(RULE_BINDINGS),1),'Only the separately reviewed Euler component is supported')
    path=contract_input_path('native_composition_admission',contract)
    require(path=='campaign-code/theory389/root/native-composition-admission-v1.json','Unexpected native admission version; router path review required')
    admission=read(path)
    require(admission.get('schema')=='Theory389NativeCompositionAdmission-v1'
        and admission.get('root_adjudicated') is True
        and type(admission.get('automatic_promotions'))is int and admission['automatic_promotions']==0
        and admission.get('status')=='ADMITTED-NATIVE-COMPOSITION','Missing native root admission')
    require(admission.get('rules')==[r[0] for r in RULE_BINDINGS]
        and admission.get('interfaces')==[INTERFACE]
        and admission.get('raw_types')==['EulerRequest388']
        and admission.get('entrypoint')==ENTRYPOINT,'Native implementation identities differ')
    dependencies=admission['dependencies'];evidence=admission['evidence']
    require(type(dependencies)is list and type(evidence)is list and evidence,'Native review/dependency pins required')
    paths=[p['path'] for p in dependencies]
    require(len(paths)==len(set(paths)) and REQUIRED_DEPENDENCIES<=set(paths),'Native dependencies missing or duplicated')
    require(admission.get('mathematical_review') in evidence and admission.get('runtime_review') in evidence,'Native mathematics and runtime review pins required')
    require(admission['mathematical_review']!=admission['runtime_review'],'Native mathematics and runtime reviews must be distinct')
    for ref in dependencies+evidence:
        require(isinstance(ref,dict) and {'path','bytes','sha256'}<=ref.keys(),'Malformed native pin')
        require(pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},'Changed native dependency or review: '+ref['path'])
    return admission

def native_declarations(contract,admission):
    if admission is None:return [],[]
    reference=contract['native_composition_admission']
    implementation=next(p for p in admission['dependencies'] if p['path']==IMPLEMENTATION)
    common=dict(arity=1,registration_campaign=389,component='Euler389',
        authority_class='root-admitted-native-composition',semantic_executable=True,
        native_source_port=False,automatic_promotions=0,root_admission=reference,
        evidence=admission['evidence'],raw_input_sorts=admission['raw_types'],
        cross_component_casts=0,intermediate_certificates_require_execution=True)
    rules=[]
    for name,source,target,callback,origin in RULE_BINDINGS:
        rules.append(dict(common,id='t389-native-rule-'+name,name=name,
            declaration_kind='native-rule',input_sorts=[source],output_sort=target,
            origin=origin,guards=['Exact raw Euler request schema and bounded positive shapes, depth, precision and operation budget',
                'Typed intermediate certificates are outputs of prior component constructors',
                'Pinned reviewed dependencies and prospective checker budget'],
            native_binding=dict(entrypoint=ENTRYPOINT,component='Euler389',implementation=implementation,callback=callback,rule=name)))
    expansion={'rule':RULE_BINDINGS[2][0],'arguments':[{'rule':RULE_BINDINGS[1][0],
        'arguments':[{'rule':RULE_BINDINGS[0][0],'arguments':[{'slot':0}]}]}]}
    interfaces=[dict(common,id='t389-native-interface-'+INTERFACE,name=INTERFACE,
        declaration_kind='native-interface',input_sorts=['EulerRequest388'],output_sort='DirichletInterval388',
        guards=['Explicit raw Euler request; all three component constructors execute within the checker budget'],
        expansion=expansion,native_binding=dict(entrypoint=ENTRYPOINT,component='Euler389',implementation=implementation,interface=INTERFACE))]
    return rules,interfaces

def install_configuration(cfg,contract,admission,capture):
    if admission is None:return cfg
    cfg['entrypoint']=ENTRYPOINT
    cfg['native_composition_extension']=dict(admission=contract['native_composition_admission'],
        entrypoint=ENTRYPOINT,component='Euler389',component_dispatch=True,
        inherited_backend=cfg['backend'],inherited_native_rules=capture['native_rules'],
        inherited_native_interfaces=capture['native_interfaces'],new_native_rules=contract['new_native_rules'],
        new_native_interfaces=contract['new_native_interfaces'],
        current_entrypoint_rule_union=capture['native_rules']+contract['new_native_rules'],
        current_entrypoint_interface_union=capture['native_interfaces']+contract['new_native_interfaces'],
        rules=deepcopy(admission['rules']),interfaces=deepcopy(admission['interfaces']),
        raw_types=deepcopy(admission['raw_types']),cross_component_casts=0,
        replaces_source_owner=False,automatic_promotions=0)
    return cfg
