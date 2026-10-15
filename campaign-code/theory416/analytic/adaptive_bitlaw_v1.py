"""Finite cylinder tests for predictable fresh-bit allocation under an actual iid law."""
from itertools import product
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json
# Stop at first1 among first3 bits, then allocate the next two bits to two consumers.
# At the capped stopping time all decisions depend only on already observed bits.
counts=Counter();conditional={}
for bits in product([0,1],repeat=5):
 tau=next((i+1 for i in range(3)if bits[i]),3)
 past=tuple(bits[:tau]);out=tuple(bits[tau:tau+2]);counts[out]+=1
 conditional.setdefault((tau,past),Counter())[out]+=1
assert len(counts)==4 and len(set(counts.values()))==1
assert all(len(c)==4 and len(set(c.values()))==1 for c in conditional.values())
# Hostile address peek: choose a source cell known to contain1 if one exists.
peek=Counter()
for bits in product([0,1],repeat=3):peek[bits[next((i for i,b in enumerate(bits)if b),0)]]+=1
assert Q(peek[1],8)==Q(7,8)
out={'schema':'Theory416AdaptiveFreshBitLaw-v1','status':'PASS','actual_common_stream_guard':'iid fair product measure is an input; a deterministic saved prefix does not verify this premise.','predictable_rule':'At bounded stopping time tau=first1 or cap3, the next two fresh bits go to two named consumers.','exact_joint_probabilities':{str(k):str(Q(v,32))for k,v in counts.items()},'conditional_history_count':len(conditional),'each_conditional_joint_law':'1/4 on all four outputs','hostile_peeking_one_probability':str(Q(peek[1],8)),'general_proof':'For every stopping cylinder {tau=n,past=w}, fresh suffix cylinders have product mass2^(-k) times the past mass. Sum disjoint stopping cylinders; extends by monotone convergence for a.s.finite tau. Repeat inductively for predictable disjoint fresh blocks.','consumer_comparison':'A recorder-controlled request may choose how many already-read bits to consume before asking for a fresh block. Inspecting an unused candidate bit before choosing its consumer breaks the proof.','atomic_output_obstruction':'Any almost-surely finite halting finite-alphabet output is countable-valued, so cannot be an exact atomless real law. A computable-real stream with never-finalized refining intervals is a different receiver.','remaining':'Actual native iid source and typed nonanticipating stream-control primitive; infinite-real completion and single physical clock.','automatic_promotions':0}
Path(__file__).with_name('adaptive-bitlaw-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS conditional fresh-bit cylinder identities and peeking hostile')
