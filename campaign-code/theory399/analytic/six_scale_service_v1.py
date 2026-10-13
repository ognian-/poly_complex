"""Strict public instantiation of the pinned seven-residue existence proof."""
from pathlib import Path
from fractions import Fraction as F
import json,re,hashlib,sys
D=Path(__file__).parent
CONTRACT_SHA='6988be1065421c210ab76cb7a7740b5470da136fb56de41eddc8c6e668997efb'
def need(v,message):
 if not v:raise ValueError(message)
def rat(x):
 need(type(x)is str and 1<=len(x)<=160 and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x),'bounded canonical rational string required')
 q=F(x);need(str(q)==x,'reduced canonical rational required');return q
def unique(rows):
 d={}
 for k,v in rows:need(k not in d,'duplicate key');d[k]=v
 return d
def execute(z):
 need(type(z)is dict and set(z)=={'schema','receiver','half','p1','p2'},'exact five fields required')
 need(z['schema']=='Theory399SixScaleRequest-v1','schema mismatch')
 need(z['receiver']=='literal-time5-Thorin-six-positive-BetaPrime-scales','receiver mismatch')
 ps=[rat(z[k])for k in ['half','p1','p2']]
 raw=(D/'six-scale-contract-v1.json').read_bytes();need(hashlib.sha256(raw).hexdigest()==CONTRACT_SHA,'contract digest changed');c=json.loads(raw);pr=c['certificate'];b=(D.parents[2]/pr['path']).read_bytes();need(len(b)==pr['bytes'] and hashlib.sha256(b).hexdigest()==pr['sha256'],'proof digest changed');cert=json.loads(b)
 for k,p,interval in zip(cert['parameter_names'],ps,cert['parameter_rectangle']):
  lo,hi=map(F,interval);need(lo<=p<=hi,'outside '+k+' domain')
 matches=[(i,r)for i,r in enumerate(cert['cells'])if all(F(v[0])<=p<=F(v[1])for p,v in zip(ps,r['parameters']))];need(bool(matches),'certified parameter coverage missing');i,r=matches[0]
 center=list(map(F,r['center']));radius=list(map(F,r['radii']));need(len(center)==len(radius)==11 and all(v>0 for v in radius),'invalid radius array');boxes=[[x-h,x+h]for x,h in zip(center,radius)]
 need(all(a>0 for a,b in boxes),'positive cone failed');need(all(boxes[j][1]<boxes[j+1][0]for j in range(4)) and boxes[4][1]<30,'strict node ordering failed');need(F(r['contraction'])<F(1,2),'contraction bound failed')
 return {'schema':'Theory399SixScaleWitness-v1','status':'certified-family-fibre-exists','parameters':dict(zip(cert['parameter_names'],map(str,ps))),'parameter_cell':i,'inverse_scale_boxes':[[str(a),str(b)]for a,b in boxes[:5]]+[['30','30']],'tilted_weight_boxes':[[str(a),str(b)]for a,b in boxes[5:]],'matched':cert['matched'],'physical_strip':cert['physical_strip'],'eighth_residue_disjoint':cert['all_eighth_disjoint'],'proof':pr,'authority':'Frozen interval-existence proof instantiation; no independently rerun contraction, exact point root or whole-law equality.','native_composition':False,'automatic_promotions':0}
def parse(raw):
 need(len(raw)<=2048,'input exceeds2048 bytes')
 return json.loads(raw,object_pairs_hook=unique,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite number')))
if __name__=='__main__':
 print(json.dumps(execute(parse(sys.stdin.buffer.read(2049))),sort_keys=True))
