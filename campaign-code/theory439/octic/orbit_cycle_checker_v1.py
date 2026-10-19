#!/usr/bin/env python3
"""Separately callable exact orbit-cycle check; never a full Chow descent test."""
import argparse,hashlib,json,sys
from pathlib import Path
from sage.all import ZZ,QQ,matrix,vector
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
RECEIVER='signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8'
FIELD='Q(zeta8,c): zeta8^4+1=0, c^2=zeta8+zeta8^3'
OMEGA='source-standard:sum((-1)^j*xj*dx0^...^omit(dxj)^...^dx5)'
def require(ok,message):
 if not ok:raise ValueError(message)
def unique(items):
 d={}
 for k,v in items:
  require(k not in d,'Duplicate JSON key');d[k]=v
 return d
def read_json(raw):return json.loads(raw,object_pairs_hook=unique,parse_constant=lambda v:(_ for _ in ()).throw(ValueError('Nonfinite JSON value')))
def checked_dependencies():
 pins=json.loads((HERE/'checker-dependencies-v1.json').read_text())['pins'];loaded={}
 for ref in pins:
  p=ROOT/ref['path'];raw=p.read_bytes()
  require(len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256'],'Changed pinned input: '+ref['path'])
  loaded[p.name]=json.loads(raw)
 return loaded
def check(q):
 require(type(q)is dict,'Request must be an object')
 allowed={'schema','receiver','field','Omega','action','subgroup','seed','multiplicity','stabilizer_divisor','target_fixed_coordinates'}
 require(set(q)<=allowed,'Unexpected request field')
 require(q.get('schema')=='Theory439OcticOrbitRequest-v1','Wrong request schema')
 require(q.get('receiver')==RECEIVER,'Wrong signed smooth receiver')
 require(q.get('field')==FIELD,'Wrong field model')
 require(q.get('Omega')==OMEGA,'Wrong source Omega')
 require(q.get('action')=='arithmetic-scheme-conjugation','Arithmetic scheme action required; coefficient eigenspace action is different')
 require(type(q.get('stabilizer_divisor'))is int and q['stabilizer_divisor']==1,'Every actual arithmetic scheme stabilizer is trivial; division is forbidden')
 seed=q.get('seed');require(type(seed)is list and len(seed)==3 and all(type(v)is int for v in seed),'Seed must be three literal integers')
 require(0<=seed[0]<8 and 0<=seed[1]<8 and 0<=seed[2]<2,'Seed out of normalized range')
 m=q.get('multiplicity');require(type(m)is int and abs(m)<=1024,'Multiplicity must be a bounded literal integer')
 h=q.get('subgroup');require(type(h)is list and all(type(v)is str for v in h) and len(h)==len(set(h)),'Distinct literal subgroup labels required')
 data=checked_dependencies();o=data['orbit-descent-output-v2.json'];w=data['orbit-image-witnesses-v1.json']
 r=next((a for a in o['subgroup_receipts']if set(a['subgroup'])==set(h)),None)
 require(r is not None,'Labels are not an actual subgroup')
 ident=o['scheme_keys'].index(seed);orb=next(v for v in r['scheme_orbits']if ident in v);oi=r['scheme_orbits'].index(orb)
 base=data['orbit-lattice-output-v1.json']['Aoki'];C=matrix(ZZ,base['orbit_in_integral_basis'])
 v=sum((C.row(o['scheme_to_class_indices'][j])for j in orb),vector(ZZ,36))
 require(list(v)==r['orbit_cycles_in_Aoki_basis'][oi],'Orbit coordinate witness mismatch')
 fixed=matrix(ZZ,r['fixed_basis']);fc=vector(ZZ,r['orbit_cycles_in_fixed_basis'][oi]);require(fc*fixed==v,'Fixed-coordinate witness mismatch')
 out=dict(status='checked',schema='Theory439OcticOrbitResult-v1',automatic_promotions=0,native_ports=0,
          receiver=RECEIVER,subgroup=r['subgroup'],fixed_field_degree=r['fixed_field_degree'],
          seed=seed,orbit_scheme_keys=[o['scheme_keys'][j]for j in orb],orbit_size=len(orb),arithmetic_scheme_stabilizer_order=1,
          multiplicity=m,primitive_coordinates=[int(m*t)for t in v],fixed_coordinates=[int(m*t)for t in fc],
          primitive_cycle_recipe='multiplicity*(sum of distinct actual scheme orbit components - 2*orbit_size*h^2)',
          orbit_image_index=r['image_index'],orbit_image_smith=r['image_smith'],
          coefficient_type='Integral cycles on the actual fixed field; cycle-class arithmetic only',
          full_Chow_descent_image_determined=False,native_composition=False)
 if 'target_fixed_coordinates'in q:
  target=q['target_fixed_coordinates'];require(type(target)is list and len(target)==r['fixed_rank'] and all(type(t)is int and abs(t)<=10**6 for t in target),'Target must have the exact fixed rank and bounded integral coordinates')
  ww=next(a for a in w['subgroups']if a['subgroup']==r['subgroup'])
  H=matrix(ZZ,ww['Hermite_basis']);U=matrix(ZZ,ww['Hermite_basis_in_orbit_cycles']);A=matrix(ZZ,r['orbit_cycles_in_fixed_basis'])
  require(U*A==H,'Hermite witness mismatch')
  qh=vector(QQ,target)*H.change_ring(QQ).inverse();den=int(qh.denominator());weights=vector(ZZ,den*qh)*U
  require(weights*A==den*vector(ZZ,target),'Explicit realization witness mismatch')
  out.update(target_fixed_coordinates=target,target_in_explicit_orbit_cycle_image=(den==1),
             minimal_positive_multiplier_in_explicit_orbit_image=den,
             orbit_coefficients_for_minimal_multiple=[int(v)for v in weights],
             orbit_representatives=[o['scheme_keys'][v[0]]for v in r['scheme_orbits']],
             target_failure_scope='Failure concerns this explicit diagonal-scheme orbit family only; other Chow cycles and equivalences are not excluded.')
 checked_dependencies()
 return out
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes();require(len(raw)<=65536,'Request exceeds byte bound')
  print(json.dumps(check(read_json(raw)),indent=2,sort_keys=True,allow_nan=False));return 0
 except (ValueError,TypeError,KeyError,OSError,StopIteration)as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0,native_ports=0)),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
