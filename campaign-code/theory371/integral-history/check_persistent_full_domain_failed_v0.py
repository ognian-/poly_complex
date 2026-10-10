"""Fresh exact reconstruction of OAI376 persistent-mark local full-domain inverse."""
from pathlib import Path
from itertools import product
import json,hashlib
R=Path.cwd();O=Path(__file__).resolve().parent
src=Path('/home/ogi-agent/github/openai/math/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026/build/persistent-history.tex');sb=src.read_bytes()
alphabet=[0,1];Q=['q0','q1'];H=['E','P','r0','r1','r2','r3'];symbols=list(product(alphabet,[0,1],H))
inst=[dict(id=i,q=q,a=a,qplus=['q1','q0','halt','q0'][i],aplus=1-a,d=[1,-1,0,1][i])for i,(q,a)in enumerate(product(Q,alphabet))]
rows=[]
def add(src,read,tgt,write,d,phase):rows.append(dict(source_control=src,read=list(read),target_control=tgt,write=list(write),displacement=d,phase=phase))
for g in inst:
 i=g['id'];gamma='g'+str(i);q=g['q'];a=g['a'];qp=g['qplus']
 for s in H:
  if s!='P':add('A_'+q,(a,1,s),'B_'+gamma,(g['aplus'],0,s),g['d'],'apply_work')
 for c,s in product(alphabet,H):
  if s!='P':
   add('B_'+gamma,(c,0,s),'R_'+gamma,(c,1,s),1,'install_mark')
   add('R_'+gamma,(c,0,s),'R_'+gamma,(c,0,s),1,'right_scan')
 for c in alphabet:add('R_'+gamma,(c,0,'P'),'C_'+qp,(c,0,'r'+str(i)),1,'write_history')
for q in Q+['halt']:
 for c in alphabet:add('C_'+q,(c,0,'E'),'L_'+q,(c,0,'P'),-1,'install_pointer')
 for c,s in product(alphabet,H):
  if s!='P':
   add('L_'+q,(c,0,s),'L_'+q,(c,0,s),-1,'left_scan')
   add('L_'+q,(c,1,s),'A_'+q,(c,1,s),0,'marked_checkpoint')
assert len(rows)==186
source_keys=[(r['source_control'],tuple(r['read']))for r in rows];assert len(set(source_keys))==len(rows)
inverse={};moves={}
for r in rows:
 key=(r['target_control'],tuple(r['write']))
 assert key not in inverse
 inverse[key]=(r['source_control'],r['read'],r['displacement'])
 t=r['target_control']
 if t in moves:assert moves[t]==r['displacement']
 moves[t]=r['displacement']
assert 'A_halt'not in [r['source_control']for r in rows]
# Alter exactly the guard that separates left-scan continuation from pointer installation.
entry=next(r for r in rows if r['source_control']=='C_q0'and r['read']==[0,0,'E'])
unsafe=dict(source_control='L_q0',read=[0,0,'P'],target_control='L_q0',write=[0,0,'P'],displacement=-1,phase='unsafe_scan_through_pointer')
assert (entry['target_control'],entry['write'])==(unsafe['target_control'],unsafe['write'])and entry['source_control']!=unsafe['source_control']
out=dict(schema='Theory371PersistentRecorderFullPartialDomain-v1',status='PASS',automatic_promotions=0,source_pin=dict(path=str(src),bytes=len(sb),sha256=hashlib.sha256(sb).hexdigest()),source_anchor='ba:persistent-compiler and independent inverse paragraph; incoming displacement belongs to target control, write full symbol identifies incoming row.',machine=dict(work_alphabet=alphabet,states=Q+['halt'],instructions=inst,full_history_alphabet=H),complete_local_table=rows,local_defined_pairs=len(rows),target_incoming_displacements=moves,exact_local_inverse_unique=True,full_tail_theorem='For arbitrary admitted bi-infinite tapes, a target control determines incoming head displacement. Undo that displacement, read the complete written symbol, and the uniquely inverted local table recovers source control/read symbol; every other tape cell is retained. Thus the actual reconstructed one-head partial global map is injective on its ENTIRE declared domain, independent of initialized reachability. Defined domain guards remain necessary.',guard_deletion_hostile=dict(entry=entry,unsafe_scan=unsafe,conclusion='Removing s!=P from leftscan creates two preimages of the same target control/written symbol; fulltail injectivity fails.'),initialized_simulation='Source-scoped import for this exact table: initialized checkpoints n have persistent workhead mark and pointer n+2; after instruction atwprime, localsteps2(n+2-wprime)+4. This receipt doesnotreplay initialized physical/PDE constructions.',retained_observer='Fullsourcecontrol,fullsymbol,absoluteheadoritsdeclaredrecoverablehistoryplacement,andwholeuntouchedtape; deleting record symbols is a changed Fold receiver.',full_parent_closed=False,native_chain_force_observer_adapter=False,arbitrary_machine_generalization='Written parameterized proof extends the same table construction to any finite deterministic instruction set; this exact receipt enumerates one genuinely new4instruction machine.')
(O/'persistent-full-domain-recorder-receipt-v1.json').open('x').write(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',defined_pairs=len(rows),full_partial_domain_inverse=True,guard_deletion_rejected=True)))
