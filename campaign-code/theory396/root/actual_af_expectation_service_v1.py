"""Strict actual labelled PF copy-expectation service; finite scope only."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,re,sys
from af_order_classification_v1 import ea,er,defect,endpoint_labels,proposed_criterion,sparse_add
R=Path(__file__).resolve().parents[3]
FIXTURE='campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json'
DIGEST='7f79423e1e46405302ffd228a5d456087583801a11ca5ca95d4d75f474c93063'

def need(x,s):
 if not x:raise ValueError(s)
def rational(x):
 need(type(x)is str and len(x)<=96 and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x),'bounded exact rational string required')
 return Q(x)
def encoded(x):return [dict(copy_row=i,copy_col=j,value=str(v))for(i,j),v in sorted(x.items())]
def unique(pairs):
 d={}
 for k,v in pairs:need(k not in d,'duplicate JSON key');d[k]=v
 return d

def execute(z):
 need(type(z)is dict and set(z)=={'schema','receiver','component','base_unit','copy_order','matrix','state','base_correction'},'exact input fields required')
 need(z['schema']=='Theory396ActualAFExpectationRequest-v1' and z['receiver']=='actual-labelled-interleaved-PF-AF','named actual labelled receiver required')
 need(z['state']=='retained-PF-density-times-uniform-six-copy' and type(z['base_correction'])is int and z['base_correction']==4,'retained PF state and reviewed coefficient4 required')
 raw=(R/FIXTURE).read_bytes();need(hashlib.sha256(raw).hexdigest()==DIGEST,'actual path fixture digest mismatch')
 fixture=json.loads(raw);cc=z['component'];need(type(cc)is int and 0<=cc<9,'component in[0,8] required')
 c=fixture['all_nine_actual_components'][cc];d=len(c['vertex_indices']);b=c['intermediate_matrix_size']
 order=z['copy_order'];need(type(order)is list and len(order)==6 and all(type(i)is int for i in order)and sorted(order)==list(range(6)),'copy_order must be a permutation of six literal copy indices')
 unit=z['base_unit'];need(type(unit)is list and len(unit)==2 and all(type(i)is int and 0<=i<b for i in unit),'actual base unit indices out of range')
 rows=z['matrix'];need(type(rows)is list and len(rows)<=36,'at most36 sparse copy units')
 x={}
 for r in rows:
  need(type(r)is dict and set(r)=={'row','col','value'},'exact matrix row fields required')
  i,j=r['row'],r['col'];need(type(i)is int and type(j)is int and 0<=i<6 and 0<=j<6,'copy matrix indices in[0,5]')
  need((i,j)not in x,'duplicate sparse matrix entry');x[i,j]=rational(r['value'])
 x={ij:v for ij,v in x.items()if v}
 labels=endpoint_labels(d,order);a=ea(x,labels);r=er(x);ar=ea(r,labels);ra=er(a);comm=sparse_add(dict(ar),ra,Q(-1))
 need(ea(a,labels)==a and er(r)==r,'conditional expectation idempotence')
 trace=lambda w:sum(v for(i,j),v in w.items()if i==j)/6
 need(trace(a)==trace(r)==trace(x),'PF-tail normalized trace preservation')
 allcomm=all(not defect(labels,i,j)for i in range(6)for j in range(6))
 need(allcomm==proposed_criterion(labels),'exact order criterion')
 def actual(w):
  return [dict(path_row=c['actual_path_copy_indices'][order[i]]['path_indices'][unit[0]],path_col=c['actual_path_copy_indices'][order[j]]['path_indices'][unit[1]],value=str(v))for(i,j),v in sorted(w.items())]
 return dict(schema='Theory396ActualAFExpectationWitness-v1',automatic_promotions=0,native_composable=False,component=cc,endpoint_count=d,base_matrix_size=b,base_unit=unit,copy_order=order,endpoint_labels=list(labels),input_actual_path_units=actual(x),endpoint_expectation=encoded(a),binary_expectation=encoded(r),endpoint_binary_commutator=encoded(comm),commutator_actual_path_units=actual(comm),expectations_commute_on_whole_copy_algebra=allcomm,tail_normalized_trace=str(trace(x)),whole_PF_value='0'if unit[0]!=unit[1]else 'retained_base_diagonal_weight * tail_normalized_trace',base_correction=4,fixture=dict(path=FIXTURE,bytes=len(raw),sha256=DIGEST),guards=['Actual labels and retained base density are required; only the six-copy tail has normalized matrix trace.','The all-stage domain and UCP conclusions use the separate written proof and require the criterion at each chosen order for strong commutation.','No original recorder/geometric core, graph-Cstar embedding, physical state identification or native composition is inferred.'])

def main():
 try:
  raw=sys.stdin.read(65537);need(len(raw)<=65536,'input exceeds65536characters')
  print(json.dumps(execute(json.loads(raw,object_pairs_hook=unique)),sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError)as e:
  print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())
