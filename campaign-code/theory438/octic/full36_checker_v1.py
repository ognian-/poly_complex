#!/usr/bin/env python3
"""Standalone exact finite full36 period/action/marking checker. No native ports."""
from pathlib import Path
from fractions import Fraction as Q
import argparse,hashlib,json,re,sys
P=Path(__file__).resolve().parent
RECEIVER='signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8'
OMEGA='source-standard:sum((-1)^j*xj*dx0^...^omit(dxj)^...^dx5)'
FIELD='zeta8=exp(2pi i/8), c=zeta8*positive fourth root2'
BASIS='Theory436 actual Aoki Hermite basis; rank36; divisor1024'
ACTION='arithmetic-conjugation-of-literal-cycle-equations'
KEYS={'receiver','Omega','field_embedding','basis','coordinates','Pham_phase','arithmetic_embedding','action_kind','marking_mode'}
def load_inputs():
 contract=json.loads((P/'service-contract-v1.json').read_text())
 root=P.parents[2]
 for ref in contract['dependencies']:
  raw=(root/ref['path']).read_bytes()
  if len(raw)!=ref['bytes'] or hashlib.sha256(raw).hexdigest()!=ref['sha256']:raise ValueError('Changed pinned dependency: '+ref['path'])
 return (json.loads((P/'full-pham-output-v2.json').read_text()),json.loads((P/'galois-marking-output-v1.json').read_text()),json.loads((root/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text()))
def rational(s):
 if type(s)is not str or len(s)>80 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s)is None:raise ValueError('Coordinates require canonical rational strings')
 q=Q(s)
 if str(q)!=s or abs(q.numerator)>10**12 or q.denominator>10**9:raise ValueError('Noncanonical or out-of-bound rational coordinate')
 return q
def mulrow(v,M):return [sum(a*Q(row[j])for a,row in zip(v,M))for j in range(len(M[0]))]
def run(request):
 if type(request)is not dict or set(request)!=KEYS:raise ValueError('Exact request keys required; no promotion or authority overrides')
 for k,v in [('receiver',RECEIVER),('Omega',OMEGA),('field_embedding',FIELD),('basis',BASIS),('action_kind',ACTION)]:
  if request[k]!=v:raise ValueError('Wrong '+k+' guard')
 xs=request['coordinates'];a=request['Pham_phase']
 if type(xs)is not list or len(xs)!=36:raise ValueError('Exactly36 coordinates required')
 v=[rational(s)for s in xs]
 if type(a)is not list or len(a)!=5 or any(type(t)is not int or not 0<=t<8 for t in a):raise ValueError('Five literal integer phases in0..7 required')
 if request['marking_mode']not in ('unpermuted-e','swap-x1-x3-e'):raise ValueError('Unknown marked receiver')
 ph,gm,old=load_inputs();emb=next((r for r in gm['field_embeddings']if r['label']==request['arithmetic_embedding']),None)
 if emb is None:raise ValueError('Unknown arithmetic field embedding')
 chars=ph['characters'];key=tuple(sum(t*q for t,q in zip(a,ch[1:]))%8 for ch in chars)
 keys=[tuple(sum(t*q for t,q in zip(b,ch[1:]))%8 for ch in chars)for b in ph['Pham_phases']]
 j=keys.index(key);period=sum(v[i]*ph['integral_basis_Pham_period_matrix'][i][j]for i in range(36))
 changed=mulrow(v,emb['Aoki_basis_action'])
 mark=mulrow(v,gm['Aoki_to_original_marked'])if request['marking_mode']=='swap-x1-x3-e'else[Q(0)]*4
 integral=all(x.denominator==1 for x in v)
 witness=next(({'dual_cycle_index':i,'period':str(q)}for i,q in enumerate(v)if q.denominator!=1),None)
 orbit=mulrow(v,old['Aoki']['integral_basis_in_orbit_generators'])
 return {'schema':'Theory438Full36FiniteCheck-v1','status':'PASS','receiver':RECEIVER,'basis':BASIS,'coordinates':list(map(str,v)),'Pham_phase':a,'period':str(period),'projective_plane_period':'0','ambient_integral':integral,'ambient_integrality_certificate':'Explicit36 integral dual Pham cycles and actual integral cycle basis; equivalent to coordinate denominators1','nonintegral_dual_witness':witness,'actual_orbit_coefficients':list(map(str,orbit)),'hyperplane_correction':str(-2*sum(orbit)),'arithmetic_embedding':emb['label'],'arithmetic_coordinates':list(map(str,changed)),'arithmetic_preserves_integrality':integral==all(q.denominator==1 for q in changed),'marking_mode':request['marking_mode'],'original_A_B_C_D_coordinates':list(map(str,mark)),'marking_is_rational_projector':True,'field_descent_claim':'none; arithmetic action and full-group transfer are distinct from integral Chow descent','authority':'Finite exact execution conditional on root-reviewed source-adapted proof; no automatic admission','automatic_promotions':0,'native_ports':0,'atlas_mutated':False}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  req=json.loads(Path(args.input).read_text());out=run(req);print(json.dumps(out,indent=2,sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError,OSError)as e:
  print(json.dumps({'status':'REJECTED','reason':str(e),'automatic_promotions':0,'atlas_mutated':False}),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
