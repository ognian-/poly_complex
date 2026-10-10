from pathlib import Path
import json,copy,hashlib
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
old=read('campaign-code/theory370/root/selected-records-input-v1.json');records=copy.deepcopy(old['records']);ident='t370-CM15-primitive-integral-rational-exceptional-Hodge-target';r=next(r for r in records if r['id']==ident)
qual=['campaign-code/theory370/root/CM15-carrier-qualification-v1.md','campaign-code/theory370/root/CM15-carrier-exact-receipt-v1.json','campaign-code/theory370/review/geometry/carrier-qualification-manifest-v1.json']
r['statement']='For full A15=Jac(C15), genus7 and H1 rank14, the exceptional Hodge wedge has eight Galois supports; its complete1001-coordinate trace has396 nonzero rational coefficients and gcd15. Dividing by15 gives a primitive INTEGRAL Hodge vector on full A15, not on the primitive dimension-four X15 factor.'
r['guards'].append('Full genus-seven Jacobian; rational factor multidegree(X15,J3,J5)=(2,1,1). Primitive refers to integral gcd-one coordinates, not the abelian carrier. Projection to wedge4H1(X15) is zero; no integral product marking is inferred.')
r['root_qualification']='Append-only correction of the v1 root carrier serializer; current claim is fullJac(C15), retaining exact14-cycle marking. Earlier immutable record/admission are historical evidence.'
r['remaining_operand']='Construct actual CH² cycle on full A15 with exact1001-coordinate primitive integral vector, retaining induced lower-factor maps and principal-polarization diagonal guards.'
r['evidence'] += [pin(p) for p in qual]
q=copy.deepcopy(r);q.update(id='t370-CM15-full-Jacobian-mixed-factor-carrier-qualification',statement='Full A15=Jac(C15) has rational cyclotomic H1 factors X15,J3,J5 of ranks8,2,4. Tau15 has mixed multidegree(2,1,1); the second exceptional orbit has(2,0,2). Both project to zero on wedge4H1(X15). The1001-coordinate primitive integral target is on full genus7 A15; X15 alone has70fourth-wedge coordinates.',remaining_operand='Construct the actual full-Jacobian mixed-factor CH² producer and prescribed target comparison; separately test all-power primitiveX15 divisor generation versus joint-factor Hodge correlations, preserving rational/integral marking distinctions.',root_qualification='Qualified full carrier and mixed Kunneth typing; no cycle, primitive-factor target or integral product decomposition supplied.',origin='Root exact character-order audit after a concrete serialized-carrier failure, independently reconstructed by fresh geometry review.',evidence=[pin(p) for p in qual]+[pin('campaign-code/theory370/geometry/CM15-rational-descent-and-surface-separator-v1.md')])
records.append(q)
freeze('campaign-code/theory370/root/selected-records-input-v2.json',dict(schema='RootSelectedReviewedRecordsInput-v1',previous=pin('campaign-code/theory370/root/selected-records-input-v1.json'),qualification=pin(qual[0]),records=records,automatic_promotions=0))
s=(R/'campaign-code/theory370/root/publish_scoped_math_v1.py').read_text()
for a,b in [
 ('selected-records-input-v1.json','selected-records-input-v2.json'),
 ('reviewed-records-v1.json','reviewed-records-v2.json'),('scoped-math-admission-v1.json','scoped-math-admission-v2.json'),
 ('reviewed-frontier-manifest-v1.json','reviewed-frontier-manifest-v2.json'),('theory370-discovery-backlog-v1.json','theory370-discovery-backlog-v2.json'),
 ('theory370-search-current-v1.json','theory370-search-current-v2.json'),('theory370-search-manual-v1.md','theory370-search-manual-v2.md'),
 ('theory370-scoped-math-publication-v1.json','theory370-scoped-math-publication-v2.json'),
 ('atlas-deltas/theory370/atlas/','atlas-deltas/theory370/qualification/atlas/'),
 ('atlas-deltas/theory370/grammar.jsonl','atlas-deltas/theory370/qualification/grammar.jsonl'),
 ('atlas-deltas/theory370/grammar-manifest.json','atlas-deltas/theory370/qualification/grammar-manifest.json'),
 ('theory370-coordinate-delta.jsonl','theory370-coordinate-delta-v2.jsonl'),('theory370-coordinate-delta.json','theory370-coordinate-delta-v2.json'),
 ('theory370-mechanism-contracts-v1.json','theory370-mechanism-contracts-qualification-v1.json')]:s=s.replace(a,b)
s=s.replace("NOTE='campaign-code/theory370/root/mathematical-adjudication-v1.md'","NOTE='campaign-code/theory370/root/CM15-carrier-qualification-v1.md'")
s=s.replace("read('atlas-deltas/theory369/reviewed-frontier-manifest-v3.json')","read('atlas-deltas/theory370/reviewed-frontier-manifest-v1.json')")
s=s.replace("lib['libraries'].append(dict(campaign='Theory370',admission=admission_ref,records=record_ref))","assert lib['libraries'][-1]['campaign']=='Theory370';lib['libraries'][-1]=dict(campaign='Theory370',admission=admission_ref,records=record_ref);lib['previous_manifest']=pin('atlas-deltas/theory370/reviewed-frontier-manifest-v1.json')")
s=s.replace("parentatlas='atlas-deltas/theory369/qualification/atlas/manifest.json'","physical_records=[records[-1]]\nparentatlas='atlas-deltas/theory370/atlas/manifest.json'")
s=s.replace("for r in records:\n add['nodes']", "for r in physical_records:\n add['nodes']")
s=s.replace("parentgrammar='atlas-deltas/theory369/qualification/grammar-manifest.json'", "parentgrammar='atlas-deltas/theory370/grammar-manifest.json'")
s=s.replace("for r in records if r['record_kind']=='scoped-result']\ngpath=", "for r in physical_records if r['record_kind']=='scoped-result']\ngpath=")
s=s.replace("pin('theory369-mechanism-contracts-v1.json')","pin('theory370-mechanism-contracts-v1.json')")
start=s.index('coord_specs=[');end=s.index('byid={r',start)
s=s[:start]+"coord_specs=[('cm15-full-joint-carrier','t370-CM15-full-Jacobian-mixed-factor-carrier-qualification',dict(full_Jacobian_dimension=7,full_H1_rank=14,full_H4_coordinates=1001,primitive_factor_dimension=4,primitive_H1_rank=8,primitive_H4_coordinates=70,tau_factor_multidegree_X15_J3_J5=[2,1,1],other_orbit_multidegree_X15_J3_J5=[2,0,2],integral_product_marking=False))]\n"+s[end:]
s=s.replace("pc=read('theory369-coordinate-delta.json')","pc=read('theory370-coordinate-delta.json')").replace("parent_manifest=pin('theory369-coordinate-delta.json')","parent_manifest=pin('theory370-coordinate-delta.json')")
s=s.replace("cfg=copy.deepcopy(read('theory369-search-current-v6.json'))","cfg=copy.deepcopy(read('theory370-search-current-v1.json'))")
s=s.replace("documentation_revision='theory370-v1'","documentation_revision='theory370-v2'")
s=s.replace("scoped_mathematical_records=len(written),pending_new_questions=len(records)-len(written)","scoped_mathematical_records=sum(r['record_kind']=='scoped-result' for r in records),pending_new_questions=sum(r['record_kind']=='pending-question' for r in records)")
s=s.replace("The full CM11 all-power divisor theorem", "The CM15 carrier is full A15=Jac(C15), genus7/H1rank14. Primitive means the integral gcd-one vector, not the dimension-four factor; its mixed factor legs and polarization diagonal remain explicit. The full CM11 all-power divisor theorem")
s=s.replace("target['active_search']=", "target['current_receiver_qualifications']={'t370-CM15-primitive-integral-rational-exceptional-Hodge-target':'t370-CM15-full-Jacobian-mixed-factor-carrier-qualification'}\ntarget['active_search']=")
freeze('campaign-code/theory370/root/carrier-publication-script-generation-v1.json',dict(source=pin('campaign-code/theory370/root/publish_scoped_math_v1.py'),logical_new_records=63,physical_new_nodes=1,physical_new_written_contracts=1,corrected_existing_record_ids=[ident],historical_records_preserved=True,automatic_promotions=0))
p=R/'campaign-code/theory370/root/publish_carrier_qualification_v1.py'
if p.exists():assert p.read_text()==s
else:p.write_text(s)
print({'new_records':63,'scoped':42,'pending':21,'physical_qualification_nodes':1})
