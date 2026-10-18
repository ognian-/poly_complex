"""Exact typed comparison of the new imported factor with the old exceptional receiver."""
import json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'campaign-code/theory433/root'
def pin(p):
 p=ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def compare(S,T):
 U=set(range(1,19));assert len(S)==len(T)==9 and S.isdisjoint({-s%19 for s in S}) and T.isdisjoint({-t%19 for t in T})
 rows=[]
 for a in range(1,19):
  bad=[s for s in U if (s in S)!=((a*s%19)in T)]
  rows.append(dict(galois_scalar=a,forbidden_embedding=bad[0]if bad else None,compatible=not bad))
 return dict(rows=rows,compatible_scalars=[r['galois_scalar']for r in rows if r['compatible']],rational_Hodge_Hom_dimension=18*sum(r['compatible']for r in rows))
S=set(range(1,10));T={1,2,4,5,7,8,9,13,16}
forward=compare(S,T);reverse=compare(T,S);selftest=compare(S,S);changed=compare(S,{2*s%19 for s in S})
assert forward['rational_Hodge_Hom_dimension']==reverse['rational_Hodge_Hom_dimension']==0
assert selftest['compatible_scalars']==[1]and changed['compatible_scalars']==[2]
assert selftest['rational_Hodge_Hom_dimension']==changed['rational_Hodge_Hom_dimension']==18
out=dict(schema='Theory433ChangedPrymCM19AdapterProbe-v1',status='PASS-SOURCE-EXECUTED-CANDIDATE',automatic_promotions=0,source=pin('campaign-code/theory429/geometry/sources/Milne-abelian-varieties.pdf'),source_window=pin('campaign-code/theory433/source-followup/Milne-fresh-source-windows-v1.txt'),old_exact_receiver=pin('campaign-code/theory377/geometry/cm19-fourbranch-proof-v1.md'),historical_bounded_obstruction=pin('campaign-code/theory376/geometry/cm19_seed_v1.py'),new_changed_receiver=pin('campaign-code/theory433/source-followup/advisory-v1.json'),hyperelliptic_type=sorted(S),exceptional_type=sorted(T),forward=forward,reverse=reverse,controls=dict(self=selftest,changed_Galois_mark=changed),new_adapter_conclusion='Every rational homomorphism from the new Prym to the exceptionalCM19 target kills the selected imported factor E=g^*g_*/144; every map from the exceptional target is killed by E. Whole-Prym complement and higher tensors remain undecided.',existing_parent='compiler-cm-primitive-field-extension',existing_question='t433-source-followup-Prym-imported-CM-factor-marked-adapters',primitive_integral_marking=False,native_composable=False,formal_proof=False,full_parent_closed=False)
p=D/'cm19-prym-adapter-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status=out['status'],forward_Hom_dimension=0,reverse_Hom_dimension=0,positive_controls=2,receiver_changed=True)))
