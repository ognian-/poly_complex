from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,gzip
D=Path(__file__).parent
s=Path('campaign-code/theory396/integral-history/shared_stream_scheduler_v2.py').read_text().replace('200000','2000000');ns={'__file__':str(D/'two_selectors_v1.py')};exec(s[:s.index('for i,j,k,b in product')],ns);execute=ns['execute'];old=ns['old'];rows=[]
for i,j,k,l in product(range(6),range(6),range(9),range(9)):
 word=old['rows'][i]['word']+old['rows'][j]['word']+format(k,'04b')+format(l,'04b');z=execute(word,2);assert z['status']=='accepted'and z['full_inverse'];index=((6*i+j)*9+k)*9+l
 rows.append(dict(graphs=[i,j],selectors=[k,l],bits=[int(k<4),int(l<4)],word=word,h_interval=[str(2*Q(index,2916)-1),str(2*Q(index+1,2916)-1)],conditional_mass='1/2916',conditional_given_graphs='1/81',native=z))
for i,j in product(range(6),repeat=2):
 rr=[r for r in rows if r['graphs']==[i,j]];assert [sum(r['bits']==list(b)for r in rr)for b in[(1,1),(1,0),(0,1),(0,0)]]==[16,20,20,25]
# Explicit growth: every added base9 digit is encoded in four fresh retained bits.
growth=[]
for m in[3,4,8,16]:
 digits=[(5*r+2)%9 for r in range(m)];word=old['rows'][2]['word']+old['rows'][5]['word']+''.join(format(k,'04b')for k in digits);z=execute(word,2);assert z['status']=='accepted'and z['full_inverse'];growth.append(dict(selector_count=m,retained_input_bits=len(word),digits=digits,native=z))
out=dict(schema='Theory397TwoIndependentNativeSelectors-v1',rows=rows,growing_storage=growth,law='Given either pair of original graph labels, selectors k,l are independent uniform9 under original conditional h law; bit1iffdigit<4. The81half-open cylinder atoms each have conditional mass1/81.',inductive_constructor='For m selectors use N=36*9^m, bin j=floor(NH), decode two base6 graph digits followed by m base9 digits. Retain34+4m binary input symbols. Independence follows exact equal cylinder lengths; full inverse returns every retained digit.',shared_numerator='A=1+B1, denominator1=1+B2, denominator2=1+B1+B2; both quotients retain the same A. The primitive machine observer reads the recovered initialized full word.',unspent_tail='R=N*H-floor(N*H) is uniform and independent of all finite cylinder labels. It is external diffuse source state unless explicitly retained; finite native image does not contain it.',physical_guard='Computed steps and cuts are machine time only. No first-passage or prescribed-force semiconjugacy asserted.',automatic_promotions=0)
with gzip.open(D/'two-independent-selectors-v1.json.gz','wt')as f:json.dump(out,f,sort_keys=True)
print('native joint atoms',len(rows),'growing states',[(x['selector_count'],x['retained_input_bits'])for x in growth],flush=True)
