"""Construct actual rational-equivalence witnesses on the original352 catalog."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import importlib.util,json,argparse,sys
ROOT=Path(__file__).resolve().parents[4]
DATA='campaign-code/theory417/root/marking/product312-compilation-v1.json'
DATA_SHA='9c58c6cb6acd02da2f929eb788461925cf5d2d61ba79fba5c1a9e49f0a7ef5ec'
ENTRY='campaign-code/theory417/root/marking/catalog_principal174_v2.py'
ENTRY_SHA='2006b3831f83069f338ffc8152e22d6b9ecd90ee2deac4e23653b26b0861d23e'
SCHEMA='Theory417OriginalProduct312Request-v1'
RECEIVER='Theory409-fixed-K3-abelian-catalog352-v1'
def need(ok,reason):
 if not ok:raise ValueError(reason)
def unique(pairs):
 out={}
 for k,v in pairs:
  need(k not in out,'Duplicate JSON key');out[k]=v
 return out
def load_principal():
 raw=(ROOT/ENTRY).read_bytes();need(sha256(raw).hexdigest()==ENTRY_SHA,'Changed principal constructor')
 sp=importlib.util.spec_from_file_location('principal174_pinned',ROOT/ENTRY);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
def construct(request):
 need(type(request)is dict and set(request)=={'schema','receiver','cycle_coefficients'},'Exact request fields required')
 need(request['schema']==SCHEMA and request['receiver']==RECEIVER,'Wrong schema or fixed geometric receiver')
 r=request['cycle_coefficients'];need(type(r)is list and len(r)==352 and all(type(a)is int and abs(a)<=100000 for a in r),'Exactly352 genuine bounded integers required')
 raw=(ROOT/DATA).read_bytes();need(sha256(raw).hexdigest()==DATA_SHA,'Changed product compilation');data=json.loads(raw);m=load_principal()
 for ref in data['inputs']:m.verify_pin(ref)
 cp=next(ref for ref in data['inputs']if ref['path'].endswith('catalog-Chow-data-v1.json'));catalog=json.loads(m.verify_pin(cp))
 cls=m.rowmul(r,catalog['generator_Hodge40']);base=dict(schema='Theory417OriginalProduct312Response-v1',receiver=RECEIVER,automatic_promotions=0,native_composable=False,data=dict(path=DATA,sha256=DATA_SHA,bytes=len(raw)))
 if any(cls):return dict(base,status='CHECKED-NONRELATION',Hodge40_residual=cls,witnesses=[])
 need(not any(r[348:]),'Independent axes/raw-graph coefficient identity failed')
 witnesses=[]
 for factor in [1,2]:
  v=r[factor-1:348:2]+[0]*18
  if not any(v):continue
  f=m.construct(dict(schema=m.SCHEMA,receiver=m.RECEIVER,divisor_coefficients=v));need(f['status']=='CONSTRUCTED','Original product divisor relation failed')
  witnesses.append(dict(factor=factor,integral_threefold=dict(ambient=data['ambient'],variables=data['variables'],ideal_generators=data['ambient_ideal']+data['actual_F_ideals'][str(factor)],dimension=3),
    rational_function=dict(pullback='projection S×Fj -> S',exact_function=f['function'],principal174_coordinates=f['relation_coordinates']),
    Weil_divisor_product_coefficients=[dict(original_catalog_index=i,coefficient=a)for i,a in enumerate(v[:174])if a],
    fixed_F_ideal=data['actual_F_ideals'][str(factor)],proof='Projection is flat; pullback of div(f) is div(prS*f), with retained prime product components and multiplicities.'))
 return dict(base,status='CONSTRUCTED',cycle_coefficients=r,witnesses=witnesses,full_original312_domain=True,
  limits=['Exact fixed352 catalog, fixed points/F1/F2/raw graphs and original integral marking only.','This constructs rational equivalences inside that additive subgroup, not arbitraryCH2 or general correspondence composition.','Written geometric proof and independent admission remain distinct from native composition or formal proof.'])
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes();need(len(raw)<=20000,'Input byte limit');r=construct(json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON'))))
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError,RecursionError,OverflowError)as exc:
  print(json.dumps(dict(status='GUARD-REJECTED',reason=str(exc),automatic_promotions=0)));return 2
 print(json.dumps(r,sort_keys=True,indent=2));return 0
if __name__=='__main__':sys.exit(main())

# adversarial changed verified source
