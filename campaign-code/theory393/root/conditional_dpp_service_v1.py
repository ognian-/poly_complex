"""Strict finite source checker on the actual six-cell gasket, not a native rule."""
from pathlib import Path
from itertools import combinations
import json,sys
from sage.all import QQ,matrix
ROOT=Path(__file__).resolve().parents[3]
INPUT_SORT='Theory393ConditionalDPPInput';OUTPUT_SORT='Theory393ConditionalDPPWitness'
def need(x,why):
 if not x:raise ValueError(why)
def enc(A):return[[str(x)for x in row]for row in A.rows()]
def execute(z):
 need(type(z)is dict and set(z)=={'schema','selected_cells'},'exact schema and selected_cells fields')
 need(z['schema']==INPUT_SORT+'-v1','input schema')
 S=z['selected_cells'];need(type(S)is list and len(S)<=6 and all(type(s)is int and 0<=s<6 for s in S)and S==sorted(set(S)),'sorted distinct literal actual cells0..5; bool/float rejected')
 a=json.loads((ROOT/'campaign-code/theory391/root/experiments/positive-c-input-v1.json').read_text());p=matrix(QQ,a['projection']);B=matrix(QQ,a['boundary']);K=matrix.identity(QQ,6)-p.transpose()*(p*p.transpose()).inverse()*p
 if S:
  G=K.matrix_from_rows_and_columns(S,S);need(G.det()>0,'source selected-coordinate full-rank guard')
  T=K-K.matrix_from_columns(S)*G.inverse()*K.matrix_from_rows(S)
 else:T=K
 need(T*T==T and T.transpose()==T,'exact conditional orthogonal projector');r=T.rank();w=[(list(s),T.matrix_from_rows_and_columns(s,s).det())for s in combinations(range(6),r)];need(all(v>=0 for s,v in w)and sum(v for s,v in w)==1,'exact DPP probability law')
 C=B*T-T*B
 return dict(schema=OUTPUT_SORT+'-v1',actual_receiver='Theory180 six-cell gasket point quotient retained in Theory391',selected_cells=S,projection=enc(T),rank=int(r),weights=[dict(subset=s,probability=str(v))for s,v in w if v],chain_commutator=enc(C),chain_compatible=not bool(C),chain_commutator_rank=int(C.rank()),authority='separately-callable-exact-finite-source-checker',native_composable=False,automatic_promotions=0,guard='A valid DPP witness need not be a chain map; chain_compatible is separately evaluated. No stochastic proposal or geometric cycle is promoted.')
def unique(pairs):
 d={}
 for k,v in pairs:need(k not in d,'duplicate JSON key');d[k]=v
 return d
if __name__=='__main__':
 try:
  z=json.load(sys.stdin,object_pairs_hook=unique);print(json.dumps(execute(z),sort_keys=True))
 except (ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));sys.exit(2)
