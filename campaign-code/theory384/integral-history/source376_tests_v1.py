from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,runpy,hashlib
D=Path(__file__).resolve().parent;O=runpy.run_path(str(D/'source376_validator_v1.py'));M=dict(states=['q','h'],halting=['h'],alphabet=['0','1'],instructions=[['q','0','q','1',1],['q','1','h','0',-1]])
M2=dict(states=['p','q','h'],halting=['h'],alphabet=['0','1'],instructions=[['p','0','q','1',0],['p','1','p','0',1],['q','0','h','1',-1],['q','1','p','1',0]])
def pair(q):return[q.numerator,q.denominator]
rows=[];fixtures=[]
for mi,m in enumerate((M,M2)):
 *_,symbols,digits,controls=O['machine'](m);B=2*len(symbols)+1;incoming={};inverse={};accepted=[];bad=0
 for c,s in product(controls,symbols):
  try:t=O['transition'](m,c,list(s))
  except ValueError:bad+=1;continue
  key=(t['control'],tuple(t['symbol']));assert key not in inverse;inverse[key]=[c,list(s)]
  incoming.setdefault(t['control'],set()).add(t['direction']);assert len(incoming[t['control']])==1
  req=dict(schema='Source376ValidatedInput-v1',machine=m,control=c,symbol=list(s),left_symbol=list(symbols[0]),left=pair(Q(digits[symbols[0]],B-1)),right=pair((Q(digits[s])+Q(digits[symbols[0]],B-1))/B),expected_direction=t['direction'])
  result=O['execute'](req);assert result['rule']==t['rule'];accepted.append(dict(source_control=c,source_symbol=s,transition=t))
  if t['rule']not in [x[0]for x in fixtures if x[1]==mi]:fixtures.append((t['rule'],mi,req,result))
 assert {x['transition']['rule']for x in accepted}==set(range(1,8))
 rows.append(dict(machine=m,radix=B,complete_symbols=len(symbols),all_rules=accepted,accepted=len(accepted),rejected=bad,inverse_lookup=[dict(destination_control=k[0],written_symbol=k[1],predecessor=v)for k,v in inverse.items()],fixed_incoming_displacements={k:list(v)[0]for k,v in incoming.items()}))
for rule,mi,req,res in fixtures:
 (D/f'validator-m{mi}-rule{rule}-input-v1.json').write_text(json.dumps(req,indent=2));(D/f'validator-m{mi}-rule{rule}-output-v1.json').write_text(json.dumps(res,indent=2))
hostiles=[]
base=fixtures[0][2]
for change in [dict(symbol=['0','P',0]),dict(symbol=['0','E',1]),dict(control='S:h'),dict(expected_direction=-1),dict(symbol=['0','missing',0]),dict(left=[0,1])]:
 q={**base,**change}
 try:O['execute'](q);raise AssertionError('Hostile accepted')
 except ValueError as e:hostiles.append(dict(input=q,reason=str(e)))
(D/'source376-all-seven-rules-v1.json').write_text(json.dumps(dict(rows=rows,hostiles=hostiles,all_legal_tuples_exhausted=True,source_generic_table_not_specific_machine=True,automatic_promotions=0),indent=2));print([(r['radix'],r['accepted'],r['rejected'])for r in rows])
