"""Strict instantiation of a pinned interval proof; no numerical root search."""
from pathlib import Path
from fractions import Fraction as F
import json,re,hashlib,sys
D=Path(__file__).parent
CONTRACT_SHA='96127f8a687d80ce8d267c424206a01eb916ce34a78e4063089b3e511d27132b'
def need(v,m):
 if not v:raise ValueError(m)
def rat(x):
 need(type(x)is str and 1<=len(x)<=160 and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x),'canonical bounded rational string required');q=F(x);need(str(q)==x,'reduced canonical rational required');return q
def unique(rows):
 d={}
 for k,v in rows:need(k not in d,'duplicate key');d[k]=v
 return d
def execute(z):
 need(type(z)is dict and set(z)=={'schema','receiver','p1','p2'},'exact four input fields required')
 need(z['schema']=='Theory398FiveScaleRequest-v1','schema mismatch');need(z['receiver']=='literal-time5-Thorin-versus-five-BetaPrime-5over2-1over2-scales','actual fixed shape/receiver required');p1,p2=rat(z['p1']),rat(z['p2'])
 raw=(D/'five-scale-contract-v1.json').read_bytes();need(hashlib.sha256(raw).hexdigest()==CONTRACT_SHA,'contract changed');contract=json.loads(raw);pr=contract['certificate'];repo=D.parents[2];b=(repo/pr['path']).read_bytes();need(len(b)==pr['bytes']and hashlib.sha256(b).hexdigest()==pr['sha256'],'proof certificate changed');c=json.loads(b)
 for p,key in [(p1,'p1'),(p2,'p2')]:
  lo,hi=map(F,c[key]);need(lo<=p<=hi,'outside certified '+key+' domain')
 matched=[(i,r)for i,r in enumerate(c['parameter_cells'])if F(r['p1'][0])<=p1<=F(r['p1'][1])and F(r['p2'][0])<=p2<=F(r['p2'][1])];need(bool(matched),'parameter coverage missing');i,r=matched[0];cent=list(map(F,r['center']));rad=list(map(F,r['radii']));need(len(cent)==len(rad)==9 and all(t>0 for t in rad),'bad certificate radii');boxes=[[x-e,x+e]for x,e in zip(cent,rad)];need(all(a>0 for a,b in boxes),'positive cone failed');need(all(boxes[j][1]<boxes[j+1][0]for j in range(3))and boxes[3][1]<25,'ordered node guard failed')
 return {'schema':'Theory398FiveScaleWitness-v1','status':'certified-family-fibre-exists','parameter_cell':i,'parameter_values':{'p1':str(p1),'p2':str(p2)},'inverse_scale_boxes':[[str(a),str(b)]for a,b in boxes[:4]]+[['25','25']],'tilted_weight_boxes':[[str(a),str(b)]for a,b in boxes[4:]],'matched':c['matched'],'physical_strip':c['physical_strip'],'seventh_residue_disjoint':c['seventh_disjoint'],'proof':pr,'authority':'Instantiation of a frozen interval-contraction theorem; no fresh independent reconstruction and no whole-law equality.','automatic_promotions':0,'native_composition':False}
if __name__=='__main__':
 raw=sys.stdin.buffer.read(2049);need(len(raw)<=2048,'input exceeds2048bytes');z=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite')));print(json.dumps(execute(z),sort_keys=True))
