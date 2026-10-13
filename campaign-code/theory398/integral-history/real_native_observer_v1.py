from pathlib import Path
from fractions import Fraction as Q
import json,gzip,math
D=Path(__file__).parent;s=Path('campaign-code/theory397/integral-history/real_observer_v1.py').read_text();ns={'__file__':str(D/'real_native_observer_v1.py')};exec(s[:s.index('rows=[]')],ns);marker=ns['marker']
# Useactualretainedmachineexecutionforatypedencoded rational/precisionargument.
s=Path('campaign-code/theory396/integral-history/shared_stream_scheduler_v2.py').read_text().replace('200000','4000000');env={'__file__':str(D/'real_native_observer_v1.py')};exec(s[:s.index('for i,j,k,b in product')],env);execute=env['execute'];old=env['old'];rows=[]
for x,bits in[(Q(5,4),8),(Q(7,4),12),(Q(3,2),16),(Q(1),20)]:
 fields=[x.numerator,x.denominator,bits];tail=''.join('1'*len(format(n,'b'))+'0'+format(n,'b')for n in fields);word=old['rows'][1]['word']+old['rows'][4]['word']+tail;out=execute(word,2);assert out['status']=='accepted'and out['full_inverse'];N=2*bits+16;lo,hi=marker(x,N);assert hi-lo<Q(1,2**bits);rows.append({'rational':str(x),'precision_bits':bits,'series_terms':N,'typed_input_word':word,'native':out,'observer_interval':[str(lo),str(hi)]})
# Boundedinverse: avoidanunboundedexactsignoraclewhen3liesintheimageinterval.
tr=[];bits=20;left,right=Q(1),Q(2);N=2*(bits+4)+16
for k in range(bits+2):
 mid=(left+right)/2;lo,hi=marker(mid,N)
 if hi<3:left=mid;branch='left'
 elif lo>3:right=mid;branch='right'
 else:
  radius=(hi-lo)/2;left=max(left,mid-radius);right=min(right,mid+radius);branch='interval-certified-stop'
 tr.append({'step':k,'branch':branch,'bracket':[str(left),str(right)]})
 if right-left<=Q(1,2**bits):break
assert len(tr)<=bits+2 and right-left<=Q(1,2**bits)
(D/'native-real-observer-resource-v1.json').write_text(json.dumps(dict(schema='Theory398ActualNativeRealObserver-v1',rows=rows,output_type='externalcomputable-realintervalobserverofretainednativeinput',inverse_trace=tr,inverse_bracket=[str(left),str(right)],resource_bound='Forx∈[1,2],y=(x−1)/(x+1)≤1/3. Logtail≤9^(−N), exponent≤2, exponentialTaylorremainder≤64*2^(−N), andexpLipschitz≤8. N=2b+16 thereforegiveswidth<2^(−b). EachobserverusesO(N)rationalseriesstepswithsharedpowersandfactorials; an explicitintegerbit-cost bounddependsontheinputnumerator/denominatorlength. Theinverseusesatmostb+2bisectionswithfixedN=2(b+4)+16; anambiguoussignproducesanarrowinverseintervalusingderivative≥2.',guards=['Actualnativeinstructiontableandfullinverseareunchanged','Seriesobserverisexternal,notanewnativeexp/Logprimitive','Branchx∈[1,2]isessential; noglobalpositiveinverse','Aretainedtypedencodingdoesnotclaimtheobserversemanticsareprimitiveinstructionexecution'],automatic_promotions=0),indent=2)+'\n');print('actualnativeobserver4inputs;bounded20bitinverse',len(tr),flush=True)
