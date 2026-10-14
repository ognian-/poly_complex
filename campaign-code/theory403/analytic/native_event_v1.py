"""Actual finite-machine arithmetic for the original forward event.
Only small literal tapes are executed; the full error schedule remains enormous.
"""
from pathlib import Path
from fractions import Fraction as F
import json,hashlib
D=Path(__file__).parent
p=Path('campaign-code/theory403/integral-history/finite_machine_arithmetic_v1.py');s=p.read_text();ns={'__file__':str(p),'__name__':'finite_machine403_callable'};exec(s,ns)
encode,unary=ns['encode'],ns['unary']
def unary(op,a,b):
 # Same literal peer transition table, larger declared stopping budget for
 # the original denominator243 and its fourfold comparator input.
 word='1'*a+'#'+'1'*b+'#';step=lambda q,s:ns['unary_step'](op,q,s)
 tape,count,h=ns['simulate'](step,list(word),'scanA',10000000)
 out=''.join(tape.get(i,'_')for i in range(len(word),max(tape)+1)).strip('_')
 assert out=='1'*(a+b if op=='add'else a*b)
 assert ''.join(tape[i]for i in range(len(word)))==word
 return dict(op=op,a=a,b=b,value=len(out),steps=count,trace_sha256=h,input_preserved=True,step_budget=10000000)
p2=Path('campaign-code/theory402/root/source_machine_comparator_v1.py');s2=p2.read_text();cmpns={'sha256':hashlib.sha256};exec(s2[s2.index('states='):s2.index('rows=[]')],cmpns)
def event(p,d,t3num,t3den):
 tape=[]
 def start(n):r=encode(n);tape.append(dict(kind='binary_to_unary',**r));return r['unary_length']
 def op(name,a,b):r=unary(name,a,b);tape.append(dict(kind='unary_arithmetic',**r));return r['value']
 pp,dd=start(p),start(d);q=op('add',pp,dd)
 p2=op('mul',pp,pp);p3=op('mul',p2,pp);p4=op('mul',p3,pp);p5=op('mul',p4,pp);d2=op('mul',dd,dd)
 # Bernstein form of original Beta(3,3)CDF: no signed cancellation.
 a=op('mul',op('mul',start(10),p3),d2);b=op('mul',op('mul',start(5),p4),dd);num=op('add',op('add',a,b),p5)
 q2=op('mul',q,q);q3=op('mul',q2,q);q4=op('mul',q3,q);den=op('mul',q4,q)
 left=op('mul',start(9),num);right=op('mul',start(4),den);c1=cmpns['run'](left,right)
 thirdleft=op('mul',start(9),start(t3num));thirdright=op('mul',start(4),start(t3den));c3=cmpns['run'](thirdleft,thirdright)
 result=c1['decision']in['lt','eq']and c3['decision']=='gt'
 x=F(p,p+d);trueF=6*x**5-15*x**4+10*x**3
 assert F(num,den)==trueF and result==(trueF<=F(4,9)and F(t3num,t3den)>F(4,9))
 return dict(source_t1=str(x),source_t3=str(F(t3num,t3den)),forward_CDF=str(trueF),numerator=num,denominator=den,
  first_comparator=c1,third_comparator=c3,event=result,arithmetic_steps=sum(t['steps']for t in tape),tape=tape)
rows=[event(1,1,7,9),event(1,2,7,9),event(1,2,4,9)]
out=dict(schema='Theory403OriginalForwardEventFiniteMachine-v1',
 event='F_Beta33(t1)<=4/9 andt3>4/9, with exact <= and > boundary conventions.',
 arithmetic_identity='For t1=p/(p+d), F numerator=10p³d²+5p4d+p5, denominator=(p+d)^5. Every operation is nonnegative add/multiply on a literal unary tape after explicit preserved binary-to-unary encoding.',
 runs=rows,
 retention='Each primitive transition system preserves its own inputs and records a trace digest; the host composes their halted outputs. A single global native program with shared-address layout and original7-rule admission is still a separate obligation.',
 cost='Unary output size is exponential in binary length. In particular95ternary digits require at least3^95 unary cells before a full literal large-law tape can be admitted; small successful cases do not certify a practical full sampler.',
 fair_extractor='For independentBernoulli4/9 trials, accept01 or10 and retain all00/11 rejects. Corrected pointwise event boundaries above can feed the same finite comparator; source prefix/tail independence remains the proved original product-law premise.',
 physical_guard='Actual CIR initial/boundary data, force, full-tail inverse and observationclock are not encoded by these finite tapes.',automatic_promotions=0,native_ports=0)
(D/'native-event-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Three original forward-event arithmetic tapes executed, including strict boundary hostile')
