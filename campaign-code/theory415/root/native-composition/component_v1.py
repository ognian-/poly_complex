"""Private candidate: literal recorder multiplication feeds a principal power.

No public native admission is implied by importing this bounded component.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util,json
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,require
ROOT=Path(__file__).resolve().parents[4]
RECORDER='campaign-code/theory415/integral-history/binary_multiplication_recorder_v1.py'
RECORDER_SHA='e53e8c498608bed1fd94a6994258caf51112771753896667d01b9cddb715d157'
PRINCIPAL='campaign-code/theory415/root/marking/principal_function_service_v1.py'
PRINCIPAL_SHA='767b37983ae88f1b8b6bc752102297ea4f17623b343e5c1164db6c3600160d7b'
RAW_TYPES=frozenset({'BinaryProductRequest415','PrincipalRelation60Seed415'})
def load_module(path,expected,name):
    require(sha256((ROOT/path).read_bytes()).hexdigest()==expected,'changed literal producer '+path)
    spec=importlib.util.spec_from_file_location(name,ROOT/path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod
recorder=load_module(RECORDER,RECORDER_SHA,'theory415_literal_binary_recorder')
principal=load_module(PRINCIPAL,PRINCIPAL_SHA,'theory415_literal_principal60')

def recorded_product(values):
    request=values[0]
    try:out=recorder.execute(request)
    except (ValueError,TypeError,KeyError) as exc:require(False,str(exc))
    if out['status']=='BUDGET_EXHAUSTED':
        return dict(status='budget-stop',value=dict(sort='RecorderPartial415',partial=out,
            guard='No product certificate and no resumable raw configuration are admitted.'))
    require(out['status']=='PASS' and type(out['value']) is int and out['value']==request['left']*request['right'],'literal product invariant')
    return dict(status='constructed',value=dict(sort='RecordedIntegerProduct415',product=out['value'],
        request=request,execution=out,source_steps=out['source_steps'],recorder_steps=out['recorder_steps'],
        authority='Actual fixed-table source and seven-rule recorder executed in this native callback.'))

def principal_power(values):
    product,seed=values
    require(type(product)is dict and product.get('sort')=='RecordedIntegerProduct415','executed product sort required')
    n=product['product'];require(type(n)is int and n>=0,'genuine nonnegative product required')
    try:
        base=principal.construct(seed)
        require(base['status']=='CONSTRUCTED','principal relation seed required; a nonrelation is not a seed')
        scaled=dict(seed,divisor_coefficients=[n*x for x in seed['divisor_coefficients']])
        out=principal.construct(scaled)
    except (ValueError,TypeError,KeyError) as exc:require(False,str(exc))
    require(out['status']=='CONSTRUCTED','scaled principal relation required')
    base_exp={f['index']:f['exponent']for f in base['function']['factors']}
    out_exp={f['index']:f['exponent']for f in out['function']['factors']}
    require(all(out_exp.get(i,0)==n*base_exp.get(i,0)for i in set(base_exp)|set(out_exp)),
        'canonical factor recipe must be the exact product power')
    return dict(status='constructed',value=dict(sort='PrincipalPower60_415',product=n,
        seed_divisor=seed['divisor_coefficients'],scaled_divisor=scaled['divisor_coefficients'],
        rational_function=out['function'],principal_response=out,
        factor_power_identity=True,source_steps=product['source_steps'],recorder_steps=product['recorder_steps'],
        exact_constructor_calls=2,automatic_promotions=0,
        scope='Executed recorder product followed by the declared60-divisor scalar-power adapter; no general AST or new relation direction.'))

RULES=(
    Rule('literal-recorder-product415',('BinaryProductRequest415',),'RecordedIntegerProduct415',recorded_product,'t415-literal-seven-rule-binary-product'),
    Rule('recorded-principal-power415',('RecordedIntegerProduct415','PrincipalRelation60Seed415'),'PrincipalPower60_415',principal_power,'t415-principal60-scalar-power-adapter'))
INTERFACES=(InterfaceSpec('Recorded-principal-power415',('BinaryProductRequest415','PrincipalRelation60Seed415'),'PrincipalPower60_415',
    (step(RULES[1].name,step(RULES[0].name,slot(0)),slot(1)),),()),)

def source_pins():
    pins={RECORDER:RECORDER_SHA,PRINCIPAL:PRINCIPAL_SHA}
    data_path=principal.DATA;raw=(ROOT/data_path).read_bytes()
    require(sha256(raw).hexdigest()==principal.DATA_SHA256,'changed principal construction data')
    pins[data_path]=principal.DATA_SHA256
    def visit(obj):
        if type(obj)is dict:
            if {'path','bytes','sha256'}<=set(obj):
                p=Path(obj['path']);require(not p.is_absolute() and (ROOT/p).resolve().is_relative_to(ROOT),'dependency path outside repository')
                b=(ROOT/p).read_bytes();require(len(b)==obj['bytes'] and sha256(b).hexdigest()==obj['sha256'],'changed geometric dependency')
                require(obj['path']not in pins or pins[obj['path']]==obj['sha256'],'conflicting dependency')
                pins[obj['path']]=obj['sha256']
            for v in obj.values():visit(v)
        elif type(obj)is list:
            for v in obj:visit(v)
    visit(json.loads(raw))
    pins[str(Path(__file__).resolve().relative_to(ROOT))]=sha256(Path(__file__).read_bytes()).hexdigest()
    return pins

def engine(given):
    require(type(given)is list and all(type(x)is dict and x.get('type')in RAW_TYPES for x in given),
        'Only two explicit raw receiver sorts; no Source cast or raw product certificate')
    return SearchEngine(ObjectRegistry(given,extra_raw_types=RAW_TYPES),extra_rules=RULES,extra_interfaces=INTERFACES,pins=source_pins())
