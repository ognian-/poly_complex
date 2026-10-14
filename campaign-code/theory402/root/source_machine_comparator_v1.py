"""Concrete finite machine in the pinned OAI tape semantics.

An order predicate is lowered; full binary arithmetic and the original atlas
recorder interface are not inferred. The comparator file itself has a sorry
in its fluid theorem and is not used as a kernel-checked proof.
"""
from pathlib import Path
from hashlib import sha256
import json
from fractions import Fraction as F
D=Path(__file__).parent;R=D.parents[2]
states=['left','to_separator','right','return','remaining','lt','eq','gt','reject']
symbols=['_','1','#','X','Y']
def transition(q,a,accept=None):
 if q in ['lt','eq','gt']:
  return None if accept is None or q==accept else ('reject',a,0)
 if q=='reject':return ('reject',a,0)
 if q=='left':
  if a=='X':return(q,a,1)
  if a=='1':return('to_separator','X',1)
  if a=='#':return('remaining',a,1)
 if q=='to_separator':
  if a in ['1','X']:return(q,a,1)
  if a=='#':return('right',a,1)
 if q=='right':
  if a=='Y':return(q,a,1)
  if a=='1':return('return','Y',-1)
  if a=='_':return('gt',a,0)
 if q=='return':
  if a=='_':return('left',a,1)
  return(q,a,-1)
 if q=='remaining':
  if a=='Y':return(q,a,1)
  if a=='1':return('lt',a,0)
  if a=='_':return('eq',a,0)
 return ('reject',a,0)
def run(a,b,accept=None):
 if type(a)is not int or type(b)is not int or min(a,b)<0:raise ValueError('nonnegative unary integers')
 word='1'*a+'#'+'1'*b;tape=dict(enumerate(word));q='left';head=0;steps=0;h=sha256()
 while True:
  x=tape.get(head,'_');v=transition(q,x,accept)
  h.update(f'{q},{head},{x},{v};'.encode())
  if v is None or q=='reject':break
  q,y,move=v;tape[head]=y;head+=move;steps+=1
  assert steps<10*(a+b+2)**2
 # Recover the entire supplied word, including an unmatched left marker.
 recovered=''.join('1' if tape.get(i,'_')in['X','Y']else tape.get(i,'_')for i in range(len(word)))
 assert recovered==word
 return dict(a=a,b=b,decision=q,halted=v is None,steps=steps,trace_sha256=h.hexdigest(),input_recoverable=True)
rows=[]
for a in range(25):
 for b in range(25):
  z=run(a,b);assert z['decision']==('lt'if a<b else'eq'if a==b else'gt');rows.append(z)
events=[]
for x in [F(1,3),F(1,2),F(2,3)]:
 u=10*x**3-15*x**4+6*x**5;z=run(9*u.numerator,4*u.denominator,accept='lt')
 assert z['halted']==(u<F(4,9));events.append(dict(coordinate=str(x),forward_uniform=str(u),machine=z))
table={q:{a:transition(q,a)for a in symbols}for q in states}
p='../openai/math/lean/ComparatorChallenges/BalancedThreeStack.lean';raw=(R/p).read_bytes()
out=dict(schema='Theory402SourceFiniteMachineComparator-v1',automatic_promotions=0,
 source=dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest()),
 source_window='FiniteMachine/TapeConfiguration/initialConfiguration/machineStep lines20-46',
 declared_states=states,declared_symbols=symbols,initial='left',blank='_',transition_table=table,
 exact_semantics='A step reads at integer head, writes one symbol, moves -1,0,+1, and changes finite state; None means halt.',
 changed_cases=rows,actual_original_density_predicates=events,
 proof='After j matched pairs, exactly j left symbols are X and j right symbols are Y. A complete return restores the head to zero. Each match decreases the number of unmarked left symbols. Exhausting a side decides the comparison. Marking is reversible from the final tape.',
 guards=['This is an actual finite-machine comparator, not a compilation of all arithmetic into the original seven-rule atlas recorder.',
 'Unary input formation from binary registers and polynomial evaluation remain separate compiler obligations.',
 'The inspected comparator fluid theorem ends in sorry; only its explicit finite-machine definitions are used here. No formal fluid proof is asserted.',
 'Choosing a halting predicate does not provide the original physical initialization, prescribed force or9/81 clocks.',
 'A deterministic rational input is not an independent diffuse source law.'],native_ports=0,whole_parent_closed=False)
p=D/'source-machine-comparator-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS625 finite-machine comparisons,3 actual source-density predicates, full tape reconstruction')
