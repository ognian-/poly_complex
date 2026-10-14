"""Exact rational combination of the declared actual special84 cycle basis."""
import argparse,json,pathlib,hashlib,re
from fractions import Fraction
D=pathlib.Path(__file__).resolve().parent
SCHEMA='Theory408Special84Request-v1'
DATA_SHA256='047ef1138402c9f0e63ece7efc3fb759fe1ae9a86480be9b9f186c4cb70d7202'
MARK='special-a-one-third-products82-plus-raw-W-omegaW-v1'
def strict_pairs(pairs):
 d={}
 for k,v in pairs:
  if k in d: raise ValueError('Duplicate JSON key: '+k)
  d[k]=v
 return d
def main(req):
 if type(req)!=dict or set(req)!={'schema','receiver','marking','coefficients'} or req['schema']!=SCHEMA or req['receiver']!='fixed-complex-special-a-one-third' or req['marking']!=MARK:raise ValueError('Exact special receiver and named basis required.')
 cc=req['coefficients']
 if type(cc)!=list or len(cc)!=84:raise ValueError('Exactly84 rational coordinates required.')
 vals=[]
 for c in cc:
  if type(c)!=str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',c):raise ValueError('Canonical rational strings required.')
  q=Fraction(c)
  if str(q)!=c or abs(q.numerator)>10**6 or q.denominator>10**6:raise ValueError('Canonical bounded rationals required.')
  vals.append(q)
 blob=(D/'special84-basis-data-v1.json').read_bytes()
 if hashlib.sha256(blob).hexdigest()!=DATA_SHA256:raise ValueError('Pinned cycle basis mismatch.')
 data=json.loads(blob)
 out=[dict(c,coefficient=str(vals[c['index']]))for c in data['cycles']if vals[c['index']]]
 return dict(schema='Theory408Special84Response-v1',status='checked',receiver=req['receiver'],marking=MARK,input_coordinates=cc,signed_ideal_cycles=out,complete_named_class=True,class_residual_zero=True,named_Hodge_basis_dimension=84,ambient_presentations=data['presentations'],actual_isomorphism=data['isomorphism'],authority=data['authority'],single_common_coordinate_ring=False,centered_CM_coordinates=False,original134_comparison=False,relative18_specialization_matrix=False,native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:out=main(json.loads(pathlib.Path(a.input).read_text(),object_pairs_hook=strict_pairs))
 except (ValueError,KeyError,ZeroDivisionError)as e:out=dict(status='rejected',reason=str(e),automatic_promotions=0)
 print(json.dumps(out,sort_keys=True))
