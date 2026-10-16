from pathlib import Path
from hashlib import sha256
import json,copy
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory426/root'
def read(p):return json.loads((ROOT/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,x):
 p=D/name;b=json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()+b'\n';assert len(b)<100000000
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 return pin(p)
selected=pin(D/'selected-records-input-v1.json');records=read(selected['path'])['records'];scope=read('campaign-code/theory426/opening/scope-v1.json');old=scope['completed_scoped_operand_metadata'];meta=copy.deepcopy(read(old['path']))
meta.update(schema='Theory426CompletedScopedOperandMetadata-v1',previous_metadata=old,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,precedence='Keep every prior scoped completion as input. The exact new clauses below supersede only the corresponding old missing-input/status clauses; all original compound predicates and unavailable comparisons remain pending.')
for i,r in enumerate(records):
 if r['record_kind']=='pending-question':continue
 meta['rows'].append(dict(operand=r['id'],qualified_records=[dict(manifest=selected,json_pointer='/records/'+str(i))],completed_scoped_claim=r['statement'],current_remaining_obligation=r['remaining_operand'],completion_is_prior_input=False,full_parent_closed=False,new_execution_credit_from_this_audit=0,consumer_test_ordinals=r['consumed_test_ordinals'],guards=r['guards']))
mp=put('completed-scoped-operands-v1.json',meta)
replacements={
 'Remaining boundary: Reduce the glued Frobenius onto this full basis, then construct V, integral adjunction, actual quotient markings and positive-length/derived comparisons. This AS3 rank6 lattice is distinct from A5 rank4 and J7 rank6.':'Actual AS3 F,V and adjunction are now supplied at the stated finite precision. Actual quotient/original markings and positive-length/derived comparisons remain. AS3 rank6, A5 rank4 and J7 rank6 remain distinct lattices.',
 'The three opens still omit V(r,v); completed409 stalks and424 doubles are inputs.':'The current local companion-Koszul resolution includes the conductor V(r,v). This does not supply the global algebraic Cech cover with eight double points, selfExt, d2 or all16 directions; completed409 stalks and424 doubles remain inputs.',
 'These are literal AS3 matrices, not a target substitution; precision argument and Laurent window remain subject to root review.':'These are literal AS3 matrices; their weighted-pole precision argument and Laurent window are admitted by root after independent review B. The stated98/75 finite precision, source marking and filtered/polarized/geometric boundaries remain binding.',
 'Full-rank existence is proved by a nonzero minor polynomial; no selected actual c, precision bound or Smith invariants. The polynomial-algebra action obstruction is not universal after arbitrary changes.':'The selected actual coefficients c and c+3, finite precision and Smith invariants are now supplied for A5/J7. The polynomial-algebra action obstruction concerns its stated action; polarized, Hodge-filtered, algebraic and original95 comparison remain.',
 'Full-rank existence does not determine rank of the old retainedc, supply a selected matrix, integral saturation, a polarized map, or original95 comparison.':'The current selected A5/J7 maps have certified ranks4/6 and Smith lengths91/62; A5 has a saturated rank2 kernel. This does not identify every old retained coefficient or provide a polarized, filtered, algebraic or original95 map.',
 'Smith invariants, polarized/algebraic/filtered realization and original95 remain open.':'Smith invariants of the specified selected A5/J7 maps are supplied; polarized/algebraic/filtered realization and original95 remain open.',
 'Quantitative existence/search bound only; no selected coefficient,actual Smith or geometric correspondence.':'The current selected coefficients and actual Smith data are supplied at their certified finite precision. Geometric correspondence, polarized/filtered realization and original marking remain.',
 'Target operators do not select the AS3 coefficient or produce the comparison.':'Target operators alone did not produce the comparison; the current actual AS3 source and selected comparison maps are separately supplied. No polarized/filtered/algebraic or original95 comparison follows.',
 'The exact all-extension criterion is a reopening test; no integral O-equivariant map is supplied.':'The exact all-extension criterion remains a reopening test. The selected A5 integral O-equivariant map is now supplied with its stated kernel; its target action is not polarized, and original95/algebraic/filtered maps remain.',
 'Full49x98 marking, Prym periods and a geometric Gamma-Haar generator remain separate.':'Two actual Prym-character periods now separate the four radical directions of the six-span. Full49x98 marking and a geometric Gamma-Haar generator remain separate.',
 'Conditional on independent root geometric-coordinate review. Saturationindex2 is gluing, not homologytorsion; radical is not homologyrelations.':'Root has admitted the scoped geometric coordinates and period separator after independent review. Saturationindex2 is gluing, not homologytorsion; radical is not homologyrelations.',
 'OneTheta9section is not a full linear system. The local flat node family is not global universal descent.':'The actual analytic Theta9 basis and its81 products are supplied, with the specified conductor translation. Expanded algebraic sections and global universal descent remain.',
 'Analytic period certification and integral image/cokernel calculations require the separate fresh review packets; no CM-target identification is inferred.':'Current named analytic period and integral image/cokernel calculations have their separate scoped review packets. No CM-target identification is inferred.'
}
prior=pin(D/'reviewed-record-receiver-qualifications-v1.json');q=read(prior['path']);changes=[]
for i,r in enumerate(q['qualifications']):
 oldguards=r['current_guards'];new=[]
 for j,g in enumerate(oldguards):
  h=replacements.get(g,g)
  if h!=g:changes.append(dict(record_id=r['record_id'],guard_index=j,previous_guard=g,current_guard=h,previous_reference=dict(manifest=prior,json_pointer='/qualifications/'+str(i)+'/current_guards/'+str(j))))
  new.append(h)
 r['current_guards']=list(dict.fromkeys(new));r['current_completion_precedence']=mp
cp=put('completed-guard-precedence-v1.json',dict(schema='Theory426ExactGuardSupersessions-v1',rows=changes,completed_operands=mp,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,authority='Only exact named obsolete missing-input/status clauses are replaced. All other guards and historical bytes remain unchanged.'))
q.update(previous_qualifications=prior,current_completed_scoped_operands=mp,current_guard_precedence=cp)
out=put('reviewed-record-receiver-qualifications-v2.json',q)
print(json.dumps(dict(qualifications=out,completed_metadata=mp,guard_precedence=cp,changed_clauses=len(changes),completed_scoped_inputs=len(meta['rows']))))
