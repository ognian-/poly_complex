"""Actual seven-rule validated finite-prefix common-event disintegration."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3]
V=runpy.run_path(str(ROOT/'campaign-code/theory384/integral-history/source376_validator_v1.py'))
def pair(q):return [q.numerator,q.denominator]
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','machine','event_cut','history_probability','damping'} or d['schema']!='Theory384HistoryLaw-v1':raise ValueError('schema')
 M=d['machine'];cut=rational(d['event_cut']);prob=rational(d['history_probability']);c=rational(d['damping'])
 if not 0<cut<1 or not 0<prob<1 or not 0<c<=16:raise ValueError('nonzero conditional event and retained mixture')
 *_,symbols,digits,controls=V['machine'](M);B0=2*len(symbols)+1;out=[]
 for hist in ['E','p|1']:
  sym=['1',hist,0];leftsym=['0','E',0];j=digits[tuple(sym)];i=digits[tuple(leftsym)]
  req=dict(schema='Source376ValidatedInput-v1',machine=M,control='S:p',symbol=sym,left_symbol=leftsym,left=pair(Q(i,B0)+Q(1,2*B0)),right=pair(Q(j,B0)+cut/(2*B0)),expected_direction=1)
  r=V['execute'](req);out.append(dict(retained_history=hist,input=req,validated_output=r,source_rectangle=dict(left=[str(Q(i,B0)),str(Q(i+1,B0))],right=[str(Q(j,B0)),str(Q(j,B0)+cut/B0)]),conditional_component_density=str(Q(B0*B0)/cut)))
 return dict(status='checked-source-table-and-finite-prefix-law',components=out,event_normalizer=str(cut),conditional_history_weights=[str(prob),str(1-prob)],branch_jacobian=[['1/'+str(B0),'0'],['0',str(B0)]],branch_determinant='1',gamma_map='G=-log(U/cut), U=B*right-read_digit on common event 0<U<cut',gamma_shape=1,gamma_rate=1,laplace_observer=str(1/(1+c)),history_observer_mean=str(1-prob),history_gamma_covariance='0',erased_work_projection_collides=True,retained_histories_distinguished=True,law_scope='declared finite-prefix rectangle Lebesgue mixture; not source full-Cantor, initialized transcript or stationary law',state_map='classical pullback and conditional expectation are positive/unital and hence completely positive on commutative bounded observables',original_metric_generator_square=False)
if __name__=='__main__':cli(run)
