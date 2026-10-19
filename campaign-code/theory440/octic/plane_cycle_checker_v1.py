"""Supplied bounded integral fixed-vector -> actual rational plane-orbit cycle.

Finite arithmetic only; written geometry and source normalization stay separate.
"""
from pathlib import Path
import argparse,hashlib,json,sys

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
RECEIVER='signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8'
OMEGA='source-standard:sum((-1)^j*xj*dx0^...^omit(dxj)^...^dx5)'
BASIS='Theory440-one-partition-plane-Q-fixed35-v2'
KEYS={'schema','receiver','Omega','action_kind','basis','target_fixed_coordinates'}
def need(q,message):
 if not q:raise ValueError(message)
def pairs(xs):
 d={}
 for k,v in xs:
  need(k not in d,'Duplicate JSON key');d[k]=v
 return d
def parse(raw):
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON number')))
def rowmul(v,M):return [sum(a*row[j]for a,row in zip(v,M))for j in range(len(M[0]))]
def read_data():
 refs=parse((HERE/'checker-dependencies-v1.json').read_text())['dependencies'];data={}
 for ref in refs:
  path=(ROOT/ref['path']).resolve();need(path.is_relative_to(ROOT),'Outside repository dependency')
  raw=path.read_bytes();need(len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256'],'Changed immutable dependency')
  data[path.name]=parse(raw)
 return data['plane-arithmetic-output-v2.json']
def check(q):
 need(type(q)is dict and set(q)==KEYS,'Exact request fields required')
 need(q['schema']=='Theory440OcticPlaneCycleRequest-v1','Wrong request schema')
 need(q['receiver']==RECEIVER,'Wrong signed receiver')
 need(q['Omega']==OMEGA,'Wrong source Omega orientation')
 need(q['action_kind']=='arithmetic-conjugation-of-actual-plane-ideals','Wrong arithmetic action')
 need(q['basis']==BASIS,'Wrong fixed integral basis')
 v=q['target_fixed_coordinates']
 need(type(v)is list and len(v)==35 and all(type(a)is int and abs(a)<=10**6 for a in v),'Exactly35 bounded literal integers required')
 data=read_data();a=data['all_plane_orbit_descent']
 F=a['fixed_basis'];O=a['orbit_cycles_in_fixed_basis'];U=a['fixed_basis_in_orbit_cycles'];V=a['integral_coordinate_duals_to_fixed_basis']
 for i in range(35):
  need(rowmul(U[i],O)==[int(i==j)for j in range(35)],'Orbit realization certificate failed')
  need([sum(x*y for x,y in zip(F[i],w))for w in V]==[int(i==j)for j in range(35)],'Integral fixed-basis certificate failed')
 weights=rowmul(v,U);need(rowmul(weights,O)==v,'Target realization failed')
 coords=rowmul(v,F);G=data['plane_sector']['Gram']
 degree=sum(coords[:-1])+8*coords[-1];square=sum(x*y for x,y in zip(rowmul(coords,G),coords))
 need(degree==8*sum(weights),'Actual orbit degree check failed')
 read_data()
 return {'schema':'Theory440OcticPlaneCycleResult-v1','status':'checked','receiver':RECEIVER,'basis':BASIS,
  'target_fixed_coordinates':v,'plane_basis_coordinates':coords,'orbit_cycle_coefficients':weights,
  'orbit_representatives_signed':a['orbit_seeds_signed'],'orbit_components':8,'field_of_cycle':'Q',
  'degree':degree,'self_intersection':square,'primitive':degree==0,'in_explicit_integral_Q_orbit_image':True,
  'orbit_image_index':1,'fixed_rank':35,'cycle_recipe':'Integer linear combination of the64 reduced Galois-orbit plane unions; negative coefficients are permitted.',
  'source_guard':'Fixed one-partition plane sector with actual signed phases and source-normalized integral period proof.',
  'full_Chow_descent_image_determined':False,'Aoki_index256_gap_repaired':False,'native_composition':False,
  'automatic_promotions':0,'native_ports':0,'atlas_mutated':False}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  raw=Path(args.input).read_bytes();need(len(raw)<=65536,'Request exceeds65536 bytes')
  print(json.dumps(check(parse(raw)),indent=2,sort_keys=True,allow_nan=False));return 0
 except (ValueError,TypeError,KeyError,OSError)as e:
  print(json.dumps({'status':'guard-rejected','reason':str(e),'automatic_promotions':0,'native_ports':0}),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
