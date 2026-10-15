from pathlib import Path
import json,hashlib,importlib.util
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('binary',D/'binary_multiplication_recorder_v1.py');M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
# Independent direct execution of the same fixed table on changed finite words.
def source(a,b):
 aa=bin(a)[2:][::-1];bb=bin(b)[2:][::-1];N=len(aa)+len(bb)+1;w={0:'L',N+1:'R'}
 for j in range(N):w[j+1]=f'{aa[j] if j<len(aa) else 0}{bb[j] if j<len(bb) else 2}00'
 q='start';h=0;steps=0
 while q!='halt':
  q,v,d=M.transition(q,w.get(h,'_'));w[h]=v;h+=d;steps+=1
  assert steps<100000
 return sum(int(w[j+1][2])*2**j for j in range(N)),steps
checks=[]
for a in range(32):
 for b in range(32):
  v,t=source(a,b);assert v==a*b;checks.append((a,b,t))
# Adaptive sqrt digits: every nonlinear leaf is run through the actual seven-rule recorder.
rows=[]
for N,p in [(2,4),(3,5)]:
 m=1;leaves=[]
 for k in range(1,p+1):
  candidate=2*m+1
  z=M.execute({'schema':'Theory415BinaryMultiplicationRecorderRequest-v1','left':candidate,'right':candidate,'recorder_step_budget':20000000});assert z['status']=='PASS'
  leaf=D/f'adaptive-sqrt-{N}-level-{k}-recorder-v1.json';leaf.write_text(json.dumps(z)+'\n')
  m=candidate if z['value']<=N*4**k else 2*m
  assert m*m<=N*4**k<(m+1)*(m+1)
  leaves.append({'precision':k,'candidate':candidate,'squared':z['value'],'selected_numerator':m,'recorder_evidence':str(leaf),'recorder_steps':z['recorder_steps']})
 rows.append({'radicand':N,'precision_bits':p,'lower':f'{m}/{2**p}','upper':f'{m+1}/{2**p}','strict_upper':True,'stopping_rule':'width=2^-p','leaves':leaves})
out={'schema':'Theory415AdaptiveBinaryArithmetic-v1','status':'PASS','automatic_promotions':0,'fixed_table_changed_direct_cases':len(checks),'source_termination_invariant':'After i processed multiplier bits, C=a*(b mod2^i), D=2^i*a, and unprocessed b bits are unchanged. Each add sweep uses a single carry and finite N-cell tape; each shift has zero overflow because N=len(a)+len(b)+1. After all multiplier bits C=ab.','adaptive_exact_sqrt':rows,'authority_boundary':'The integer comparison/loop controller is explicit ordinary code composing actual checked recorder multiplication leaves. It is not yet one lowered finite-table adaptive controller, a native atlas operation-DAG port, a transcendental period certificate, or a physical clock.','remaining':'Lower the comparison/refinement controller into one retained finite table and connect actual interval/source observations, preserving full tape history and operation costs.'}
(D/'adaptive-arithmetic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS1024 finite table cases and9 actual recorder adaptive sqrt leaves')
