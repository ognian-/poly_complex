"""Separately callable typed interval observer for the original x+x^x marker."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys,math,argparse
sys.set_int_max_str_digits(0)
D=Path(__file__).parent
s=Path('campaign-code/theory397/integral-history/real_observer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);marker=ns['marker']
def check(request):
 if set(request)!={'schema','numerator','denominator','precision_bits','composition'} or request['schema']!='OriginalMarkerRationalRequest-v1':raise ValueError('typedrequestschema')
 p,q,b=[request[k]for k in['numerator','denominator','precision_bits']]
 if any(type(z)is not int for z in[p,q,b])or q<=0 or not 1<=b<=128:raise ValueError('integerprecisiondomain')
 x=Q(p,q)
 if not 1<=x<=2:raise ValueError('originalmarkerbranch[1,2]')
 mode=request['composition']
 if mode not in['marker','normalized-marker-then-marker']:raise ValueError('operation-closed-DAG-required')
 extra=8 if mode!='marker'else 0;N=2*(b+extra)+16;lo,hi=marker(x,N);dag=['rational-input','positive-log-interval','real-exp-interval','rational-add']
 if mode!='marker':
  # 1+(F(x)-2)/4 lies in[1,2], F=x+x^x, range F([1,2])=[2,6].
  a=1+(lo-2)/4;c=1+(hi-2)/4;den=2**(b+extra);a=Q((a*den).__floor__(),den);c=Q((c*den).__ceil__(),den);a=max(Q(1),a);c=min(Q(2),c)
  if not 1<=a<=c<=2:raise ValueError('normalizedcompositionbranch')
  lo=marker(a,N)[0];hi=marker(c,N)[1];dag+=['subtract2-divide4-add1-and-outward-dyadic-round','positive-log-interval','real-exp-interval','rational-add']
 assert lo<=hi and hi-lo<Q(1,2**b)
 B=max(abs(p).bit_length(),q.bit_length(),b+extra+2);height=max(lo.numerator.bit_length(),lo.denominator.bit_length(),hi.numerator.bit_length(),hi.denominator.bit_length())
 bound=2**14*N**10*(B+math.ceil(math.log2(N))+1)**3
 return {'interval':[str(lo),str(hi)],'width_lt_requested':True,'precision_bits':b,'series_terms':N,'input_bits':B,'output_height_bits':height,'elementary_bit_operation_upper_bound':bound,'DAG':dag,'native_status':'externaltypedcomputable-realobserver; rationalarithmeticnodes only; no new native exp/Log primitive','automatic_promotions':0}
def selftest():
 rows=[]
 for p,q,b,mode in[(17,13,24,'marker'),(19,11,18,'marker'),(17,13,12,'normalized-marker-then-marker')]:
  req={'schema':'OriginalMarkerRationalRequest-v1','numerator':p,'denominator':q,'precision_bits':b,'composition':mode};rows.append({'request':req,'result':check(req)})
 hostile=[]
 for changes in[{'denominator':0},{'numerator':3,'denominator':1},{'precision_bits':0},{'composition':'marker-then-marker'},{'precision_bits':True}]:
  req=dict(rows[0]['request']);req.update(changes)
  try:check(req)
  except ValueError as e:hostile.append({'input':req,'rejected':str(e)})
  else:raise AssertionError('hostile accepted')
 # Actual unchanged native instruction table transports the new rational/precision input.
 code=Path('campaign-code/theory396/integral-history/shared_stream_scheduler_v2.py').read_text().replace('200000','4000000');env={'__file__':__file__};exec(code[:code.index('for i,j,k,b in product')],env)
 fields=[17,13,24];tail=''.join('1'*len(format(n,'b'))+'0'+format(n,'b')for n in fields);word=env['old']['rows'][1]['word']+env['old']['rows'][4]['word']+tail;run=env['execute'](word,2);assert run['status']=='accepted'and run['full_inverse']
 out={'schema':'Theory399OriginalMarkerTypedService-v1','valid_changed_inputs':rows,'hostile_rejections':hostile,'actual_native_typed_tail':{'word':word,'fields':fields,'run':run},'resource_derivation':'For N=2(b+8)+16, y=(x-1)/(x+1)<=1/3; logarithm/exponential remainder bounds are inherited. Rational logarithm intermediates use at mostO(N^2(B+logN)) bits under naive denominator products; exponential terms and accumulated products admitO(N^4(B+logN)) bits. Naive arithmetic/gcd and at mostO(N^2) such operations lie below the conservative2^14*N^10*(B+ceil(log2N)+1)^3 bound. Intermediate enclosures round outward to denominator2^(b+8), retaining the complete error budget and bounding the next input height by b+10. Normalized composition has derivative<=9 on[1,2] and outer affine derivative1/4;8guardbits dominate error amplification. The bound describes observer arithmetic, not native machine steps or physical time.','original_EML_completeness_guard':'A finite interval algorithm plus typed real-output limit does not place exp/log/floor/limit in the HSI operation signature or prove all smooth functions EML-generated.','automatic_promotions':0}
 (D/'original-marker-typed-service-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('typed marker3newinputs5hostiles;native',run['steps'])
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--request');ap.add_argument('--selftest',action='store_true');a=ap.parse_args()
 if a.selftest:selftest()
 elif a.request:print(json.dumps(check(json.load(open(a.request)))))
 else:ap.error('--request JSON or --selftest required')
