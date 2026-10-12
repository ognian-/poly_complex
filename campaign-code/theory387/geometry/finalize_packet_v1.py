from pathlib import Path
import json,gzip,hashlib,datetime,collections
P=Path('campaign-code/theory387/geometry');root=str(Path.cwd())+'/'
def read(f):
 return json.load(gzip.open(P/f,'rt'))if f.endswith('.gz')else json.loads((P/f).read_text())
def write(f,x):
 if f.endswith('.gz'):
  with gzip.open(P/f,'wt')as g:json.dump(x,g,ensure_ascii=False)
 else:(P/f).write_text(json.dumps(x,indent=2,ensure_ascii=False))
def portable(x):
 if isinstance(x,dict):return{k:portable(v)for k,v in x.items()}
 if isinstance(x,list):return[portable(v)for v in x]
 if isinstance(x,str)and x.startswith(root):return x[len(root):]
 return x
for f in ['candidate-records-v1.json','test-applications-v1.json','source-applications-v1.json','checker-contracts-v1.json','necessary-input-pins-v1.json']:
 write(f,portable(read(f)))
b=read('binding-applications-v2.json.gz');examples=[]
for x in b['bindings']:
 # This shared object is an index only and MUST NOT carry a different parent's context.
 x['facet_application'].pop('literal_current_context',None)
 x['facet_application']=portable(x['facet_application'])
 c=x['current_context'];a=x['per_receiver_guard_analysis'];a['exact_binding_context']=c
 a['authority']='advisory inherited guard comparison applied to changed construction; reviewer adjudication required'
 a['completed_original_target_execution']=False
 guards=c.get('literal_registered_guards',[]);req=c.get('current_remaining_operand',c.get('explicit_prospective_request',''))
 a['literal_requested_remaining_operand']=req;a['literal_registered_guards_checked']=guards
 # Concrete receiver mismatch, rather than a same-parent inference.
 joined=json.dumps(c,ensure_ascii=False).lower();mis=[]
 if 'c11' in joined and ('×c11'in joined or 'xc11'in joined):mis.append('The declared original receiver is characteristic-zero C11×C11. The new25-dimensional specialNS/Rosati matrix is for the characteristic3 Jacobian A overF243, and is neither that product lattice nor a map to it. The newA3(4,1,1) block is also a different Kunneth multidegree. No integral cross-receiver identification is supplied.')
 if any(z in joined for z in ['h1','h¹','four-kernel','fourfactor']):mis.append('The actual available polarization projector factors through a middleH2 line, while the requested source map includesH1 or an ordered fourfactor target. Its degree rules out treating that projector as the missing map; CM15 gives complex localforms only.')
 if any(z in joined for z in ['full84','full95','full2540','all84','all95']):mis.append('The new explicit chain map is on an addressed three-edge sign circle and the new harmonic periods are on a propergenus7cover. Neither includes the full literal84/95/2540 coefficient-indexed attachments, so original integral boundary/extension tests remain pending.')
 if any(z in joined for z in ['native','eml']):mis.append('The concrete geometry scripts/checker return explicit mathematical matrices or bounded series, but do not accept the declared original native receiver object and do not implement its native output adapter. This realization guard is not discharged by the numerical or written result.')
 if any(z in joined for z in ['chow','descent']):mis.append('NewCM11 curves have completeoffdiagonal25-entry functionals, but invariantdegreeimage isstill5Z in the enlargedclass. Equality of functionals, rational averaging, and the positiveGram certificate give no compatibleChowdescent.')
 if any(z in joined for z in ['saturat','integral lattice']):mis.append('Integral saturation is certified only for the actualA3(4,1,1) exterior block and actualHermitianF3fixedlattice; the special25divisorRosati determinant alone supplies a producerlattice covolume, not fullambientNS saturation on this literal receiver.')
 a['concrete_receiver_mismatches']=mis
 if mis:examples.append((x['commitment_id'],x['facet_id'],len(mis)))
b['binding_analysis_scope']='Eachouter currentcontext governs its own binding. Sharedfacet links are evidenceindices only. Mathematicalguard comparisons remain advisory; no originaltarget execution is asserted.'
write('binding-applications-v2.json.gz',b)
# v1 remains a historical generated index, explicitly superseded.
f=read('facet-application-index-v1.json.gz')
for x in f['facets']:x.pop('literal_current_context',None)
write('facet-application-index-v2.json.gz',portable(f))
s=read('binding-review-status-v1.json');s['concrete_receiver_mismatch_rows']=len(examples);s['authority']='Advisory guard analysis; no completedoriginaltargetexecution. Query-only missingrows listed separately.';write('binding-review-status-v2.json',s)
write('successor-frontier-v1.json',dict(new_leads=[dict(id='actual-cycle-Rosati-metric-adapter',question='Extend actualendomorphism recipe Grammatrices with integral marking and verify covolume under honest maps; cannot infercycles frommetric.',evidence='CM11-special-orbits-v1.json'),dict(id='isolated-coset-gradient-to-common-cover',question='Use certifiedN101finiteinput on a concretecommon nonsplit Weilcover, retainphases, then constructactualrationalH1 sourcekernels.',evidence='CM15-actual-gradient-tail-v1.json'),dict(id='mixed-Frobenius-curve-higher-orbit',question='Add actualendomorphism curves withpi2 or longerwords to the rank15functional lattice and recompute fixeddegreeimage before seekingChowdescent.',evidence='CM11-enlarged-curve-lattice-v1.json'),dict(id='CM19-genus9-mixed-Jacobian',question='Produce genus>=9curve orproper surface whoseclass has oddmixedpart and actualmaptoB19; newgenus2H1alonefails.',evidence='CM19-nonample-newH1-v1.json')],all_original_parent_questions_remain_open=True,automatic_promotions=0))
print('Final portable metadata; concrete per-binding mismatches',len(examples),'of',len(b['bindings']))
