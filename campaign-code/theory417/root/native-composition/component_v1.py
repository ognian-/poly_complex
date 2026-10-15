"""Actual full174 function DAG then geometric pullback on one original S×Fj.

Only source divisors and explicitly fixed factor bindings are raw types. No raw
constructed-function value can enter this component's object registry.
"""
from common417_v1 import ROOT,D,read,checked,module,pin,need
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,require,digest

RAW_TYPES=frozenset({'PrincipalRelation174_417','OriginalFixedFactor417'})
INTERFACE='Principal174-original-product417'
OUTPUT='OriginalProductPullback417'
RULE_NAMES=['construct-full174-function417','pullback-original-fixed-factor417']

def principal_producer():
 spec=read(D/'principal174-dependencies-v1.json')
 for p in spec['dependencies']:checked(p)
 return module(next(p for p in spec['dependencies']if p['path']==spec['entrypoint']),'theory417_native_full174'),spec

def construct_function(values):
 request=values[0]
 principal,spec=principal_producer();calls=[0];terms=[0];row=principal.rowmul
 def measured(v,matrix):
  calls[0]+=1;terms[0]+=len(v)*len(matrix[0]);return row(v,matrix)
 principal.rowmul=measured
 try:out=principal.construct(request)
 except(ValueError,TypeError,KeyError,OSError,AssertionError)as e:require(False,str(e))
 finally:principal.rowmul=row
 for p in spec['dependencies']:checked(p)
 cost=dict(principal_constructor_calls=1,matrix_vector_products=calls[0],matrix_multiply_add_terms=terms[0],geometric_pullback_calls=0,explicit_dependency_checks=2*len(spec['dependencies']))
 if out['status']!='CONSTRUCTED':return dict(status='obstructed',value=dict(sort='NonprincipalClass417',checked_response=out,primitive_costs=cost,residual='Nonzero fixed NS class; no function constructed.',automatic_promotions=0))
 body=dict(sort='ConstructedFunction174_417',source_request=request,principal_response=out,primitive_costs=cost,automatic_promotions=0)
 body['construction_digest']=digest(body)
 return dict(status='constructed',value=body)

def pullback_function(values):
 f,binding=values
 require(type(f)is dict and set(f)=={'sort','source_request','principal_response','primitive_costs','automatic_promotions','construction_digest'} and f['sort']=='ConstructedFunction174_417','Actual constructed full174 intermediate required')
 require(digest({k:v for k,v in f.items()if k!='construction_digest'})==f['construction_digest'],'Changed non-scalar construction payload')
 require(type(binding)is dict and set(binding)=={'schema','receiver','factor','fixed_F_ideal'},'Exact original fixed-factor fields required')
 require(binding['schema']=='Theory417OriginalFactorRequest-v1' and binding['receiver']=='Theory409-fixed-K3-abelian-catalog352-v1','Original fixed product receiver required')
 require(type(binding['factor'])is int and binding['factor']in (1,2),'Genuine factor1or2 required')
 spec=read(D/'product312-dependencies-v1.json')
 for p in spec['dependencies']:checked(p)
 data_ref=next(p for p in spec['dependencies']if p['path'].endswith('/product312-compilation-v1.json'));data=read(data_ref['path'])
 j=binding['factor'];require(binding['fixed_F_ideal']==data['actual_F_ideals'][str(j)],'Changed original F ideal')
 out=f['principal_response'];require(out['status']=='CONSTRUCTED' and out['receiver']=='Theory417-actual-catalog192-fullrank174-retained-individual-places','Constructed original K3 function required')
 r=out['divisor_coefficients'];require(r==f['source_request']['divisor_coefficients'],'Changed intermediate divisor')
 if any(r[174:]):return dict(status='obstructed',value=dict(sort='ExtendedCatalogFunctionPartial417',actual_function=out,construction_digest=f['construction_digest'],residual='Function is constructed on the full192 catalog, but nonzero last18 coefficients prevent a divisor in the original352 product support.',remaining_extended_coefficients=r[174:],primitive_costs=dict(geometric_pullback_calls=0,explicit_dependency_checks=len(spec['dependencies'])),reopening_conditions=['Construct and independently admit actual additional product prime supports, with a comparison to original352.'],automatic_promotions=0))
 cycles=[0]*352
 for i,a in enumerate(r[:174]):cycles[2*i+j-1]=a
 value=dict(sort=OUTPUT,factor=j,receiver=binding['receiver'],integral_threefold=dict(ambient=data['ambient'],variables=data['variables'],ideal_generators=data['ambient_ideal']+data['actual_F_ideals'][str(j)],dimension=3),fixed_F_ideal=data['actual_F_ideals'][str(j)],rational_function=dict(pullback='projection S×Fj -> S',exact_function=out['function'],principal174_coordinates=out['relation_coordinates']),cycle_coefficients=cycles,source_divisor_coefficients=r,construction_digest=f['construction_digest'],source_data=out['data'],product_data=data_ref,proof='Projection is flat; pullback of div(f) is div(prS*f), retaining original product primes and multiplicities.',primitive_costs=dict(principal_constructor_calls=0,geometric_pullback_calls=1,cycle_assignments=174,explicit_dependency_checks=2*len(spec['dependencies'])),automatic_promotions=0,scope='Fixed original support only; arbitrary CH2 and general correspondence composition remain open.')
 for p in spec['dependencies']:checked(p)
 return dict(status='constructed',value=value)

RULES=(Rule(RULE_NAMES[0],('PrincipalRelation174_417',),'ConstructedFunction174_417',construct_function,'t417-full174-actual-rational-function'),Rule(RULE_NAMES[1],('ConstructedFunction174_417','OriginalFixedFactor417'),OUTPUT,pullback_function,'t417-flat-pullback-original-fixed-product'))
INTERFACES=(InterfaceSpec(INTERFACE,('PrincipalRelation174_417','OriginalFixedFactor417'),OUTPUT,(step(RULE_NAMES[1],step(RULE_NAMES[0],slot(0)),slot(1)),),()),)

def source_pins():
 refs=[pin(__file__),pin(D/'common417_v1.py')]
 for family in ['principal174','product312']:
  p=D/(family+'-dependencies-v1.json');refs+=[pin(p)]+read(p)['dependencies']
 result={}
 for ref in refs:
  checked(ref);require(ref['path']not in result or result[ref['path']]==ref['sha256'],'Conflicting source dependency');result[ref['path']]=ref['sha256']
 return result

def engine(given):
 require(type(given)is list and all(type(x)is dict and x.get('type')in RAW_TYPES for x in given),'Only explicit relation and original fixed factor raw sorts; no constructed function injection or cross-component cast')
 return SearchEngine(ObjectRegistry(given,extra_raw_types=RAW_TYPES),extra_rules=RULES,extra_interfaces=INTERFACES,pins=source_pins())
