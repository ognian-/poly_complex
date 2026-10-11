"""Complete individual geometry advisory passes, with full guard conservation."""
import datetime,gzip,hashlib,json,pathlib,sys
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2]
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):b=pathlib.Path(p).read_bytes();return json.loads(gzip.decompress(b)if b[:2]==b'\x1f\x8b'else b)
def write(n,x):
 p=P/n;b=canon(x)
 if p.exists():assert canon(read(p))==b,p;return pin(p)
 p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b+b'\n');return pin(p)
assert (P/'before-constructor-seal-v1.json').exists()
A=read(P/'inventory-exposure-v1.json.gz');F={}
for b in A['incidences']:F.setdefault(b['facet_id'],b)
old=read(ROOT/'campaign-code/theory375/geometry/193-individually-authored-facet-tests-v1.json');oldrole={f['facet_id']:f['source_role']for f in old['facets']}
text=[s.split('\t',1)for s in (P/'authored-facet-probes-v1.tsv').read_text().splitlines()];assert len(text)==205 and [int(r[0])for r in text]==list(range(205));assert len({r[1]for r in text})==205
oldprofiles=read(ROOT/'campaign-code/theory375/geometry/authored-source-profiles-and-primary-reads-v1.json.gz')['profiles']
effects={
'cm19':'Exact receiver-local seed reduction: mixed(1,3) graph-polynomial projection, actual degree343 eta pullbacks and K-cyclic determinant Norm(z)*(−391363). All divisor/isogeny/Fourier constructions on arbitrary C/B powers have even aggregate parity and cannot furnish the missing odd-odd seed. Source surface criterion still needs actual rational maps and a nonzero ordered period.',
'cm15':'The actual rank32 integral su lattice has bracket exponent10. The local same-circle-extension ratio characters vanish on explicit commutator levels2^23,3^10,5^15,31^10. Full global level retains its unramified nonsplit compact guard; rational same-surface H1 and nonzero period remain missing.',
'boundary':'Source evaluation/residue is a chain map only with the declared unipotent constant-Tate variation, explicit monodromy and cohomological weight shift. New graph-polynomial Kunneth projections are rational proper operations and cannot supply the original integral boundary cone or its physical cycles. The completed C5 physical periods remain input.',
'abel':'The source CK-generation result is for the smooth proper genus2 stack with zero or one marking. The actual C5 Jacobian and CM19 elliptic cross are different proper receivers; their maps carry no automatic stack or original affine marking. The eta map illustrates an actual algebraic isogeny with explicit kernel and non-scalar metric.',
'cubic':'The source all-scale valuation lemma requires one uniform bound across infinitely many substitutions. The frozen fullninevariable QQ [0,1,3] Fano ideal remains a prospective exact-elimination question. Its prior incomplete Groebner computation and each retained ramified/residue family stay pending; retrieval supplies no new certificate or characteristic-zero plane.',
'spin':'The primary moment source explicitly assumes a closed connected spin Hamiltonian space and proves relative spin of the actual action-moment Lagrangian via an anti-symplectic involution and pi1 left inverse. Actual branes, Novikov data, deformed m0, ordered products and continuation remain receiver-specific. eta acts invertibly on its own mod2 spin torsor but is not a metric similitude or the original moment correspondence.',
'rees':'The primary source quantifies discrepancy-shifted valuation order over every regular function and requires the oriented logCY/Fano, ample boundary, finite-generation and integral central-fibre hypotheses. The current affine Fano ideal, local SU congruence and abelian projector supply none of this geometric family data.',
'node':'The exact source uses separating smooth sections, general stability, simple sheaves, base-line-bundle normalization and relative rigidification. Its product isomorphism does not calculate the original six/fifteen closure-cycle images or genus10 marked graph action. Those full tests are retained literally.',
'ordered':'The KS source needs an actual nonzero algebraic map on its own full-SO receiver or the stated rational quadratic locus, full ordered Clifford tensor and q(w,w) normalization. The new CM19 field-cyclic orbit is a different proof on a different module and supplies no KS/cubic seed.',
'numerical':'The Hermitian source proves rational coefficients only after actual spanning cycles and an invertible rational intersection matrix. Integral Chow-to-numerical kernels, determinant4 saturation and characteristic-zero maps do not follow. The new cyclic index391363 is explicitly only a rational-basis lattice index on K.',
'derived':'The exact formal-Lie source retains derived tensors, p-nilpotence, right-V maps and opposite/left-module convention; its nonreduced alpha_p example exposes loss in cokernels. The new tower Z←2Z←... has lim0 and lim1=Z2/Z, providing an independent obstruction to promoting finite comparisons to infinite solid/prismatic/native limits.',
'field':'The primary source uses Hasse-Schmidt binomial coefficients and a uniform Laurent valuation bound. Fresh integer formal conjugation f(m f^-1) retains lower coefficients over Z; it provides no Frobenius/crystalline or general residue-field map for the declared receiver.',
'jet':'The new exact formal coordinate change f(x)=x+x² gives f(m f^-1)=m x+(m²−m)x²+2m(1−m)x³+... . Thus symbol m does not determine the full nonlinear jet. Native coordinate transitions, positive analytic carrier, global metric, EML and response maps remain explicit original operands.',
'metric':'The actual eta Rosati product eta*eta_bar has degree3, so the degree343 algebraic isogeny is not a scalar metric similitude. The full tensor, its volume determinant, cohomological action and declared prior are separate. The original5/9 versus sqrt5/3 graph qualifier remains operative.',
'center':'The source complex centering coefficient divides by1−Echi; generation and nontrivial unitary character give nonzero complex denominator, not a unit over the requested integral ring. Finite-order cover and harmonic representative require their own inputs and the retained splitting is not erased.',
'parity':'The source branch rule uses generic multiplicity at each actual smooth center in a specified blowup order. Its exceptional odd/even branching is distinct from the new isotypic cohomology parity. Strict transforms, global semistability and native cycle square remain actual producer obligations.'}
artifacts={'cm19':'CM19-one-seed-cyclic-producer-reduction-v1.json','cm15':'CM15-integral-Lie-bracket-saturation-v1.json'}
profiles={};reads=[]
for role,oldp in oldprofiles.items():
 cards=[]
 for q in oldp['source_cards']:
  c=q['full_record'];cards.append(c)
  for an in c.get('anchors',[]):
   f=(ROOT/an['path']).resolve();b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==an['sha256'];ln=b.decode().splitlines();reads.append(dict(role=role,source=pin(f),start_line=an['start_line'],end_line=an['end_line'],literal_lines=ln[an['start_line']-1:an['end_line']],mechanism_id=c.get('mechanism_id')))
 profiles[role]=dict(exact_source_cards=cards,actual_new_receiver_adjudication=effects[role],new_evidence=pin(P/artifacts.get(role,'auxiliary-guard-pilots-v1.json')),no_source_theorem_imported_wholesale=True,automatic_promotions=0)
sp=write('selected-source-profiles-and-primary-reads-v1.json.gz',dict(profiles=profiles,actual_primary_reads=reads,mirror_mutations=0,source_and_constructor_domains_separate=True))
cache={};aliases=[]
def resolve_manifest(r):
 m=r['manifest'];p=ROOT/m['path'];key=(m['path'],m['sha256'])
 if key not in cache:
  raw=p.read_bytes();assert len(raw)==m['bytes']and hashlib.sha256(raw).hexdigest()==m['sha256'];cache[key]=read(p)
 v=cache[key]
 for t in r.get('json_pointer','').split('/')[1:]:v=v[int(t)]if isinstance(v,list)else v[t.replace('~1','/').replace('~0','~')]
 if r.get('canonical_sha256'):assert hashlib.sha256(canon(v)).hexdigest()==r['canonical_sha256']
 return v
def guards(x,path='',inside=False):
 out=[]
 if isinstance(x,dict):
  if inside and 'manifest'in x and 'json_pointer'in x:
   v=resolve_manifest(x);aliases.append(dict(path=path,ref=x,resolved=v));out.extend(guards(v,path+'/RESOLVED',True))
  for k,v in x.items():
   if 'guard'in k.lower()and v is not None:out.append(dict(field_path=path+'/'+k,full_value=v));out.extend(guards(v,path+'/'+k,True))
   else:out.extend(guards(v,path+'/'+k,inside))
 elif isinstance(x,list):
  for i,v in enumerate(x):out.extend(guards(v,path+'/'+str(i),inside))
 elif isinstance(x,str)and x[:1]in ['{','[']:
  try:out.extend(guards(json.loads(x),path+'/PARSED_JSON',inside))
  except (ValueError,TypeError):pass
 return out
facets=[]
for i,(fid,b)in enumerate(F.items()):
 role=oldrole.get(fid)
 if role is None:
  role='cm15'if 'CM15'in fid else 'cm19'if 'CM19'in fid else 'boundary'
 facets.append(dict(facet_index=i,facet_id=fid,role=role,authored_prospective_test=text[i][1],actual_probe_kind='Exact original-question prospective retrieval plus selected primary-source hypothesis/receiver investigation; additional construction only where explicitly pinned.',source_mechanism_profile=dict(manifest=sp,json_pointer='/profiles/'+role),receiver_feedback=effects[role],new_evidence=profiles[role]['new_evidence'],original_full_scope_pending=True,automatic_promotions=0))
fp=write('205-authored-facet-passes-v1.json',dict(facets=facets,count=205,automatic_promotions=0));find={f['facet_id']:i for i,f in enumerate(facets)}
parentpass={
'affine-pochhammer-full-period-producer':'The exact boundary-source evaluation/residue map requires original full84/95 coefficients, integral deck marks, all resonant branches and Tate/weight extensions. The new rational graph projector is not that map; completed physical C5 periods are retained as a different supplied input.',
'categorical-moment-floer-adapter':'Closed-spin/Hamiltonian/fixed-locus/pi1 source hypotheses were inspected on every retained facet. eta gives an actual invertible spin-torsor action but non-scalar metric, while formal coordinate conjugation preserves necessary lower jet terms. Original branes, Novikov potentials, disk/quilt products and categorical response maps remain absent.',
'compiler-cm-primitive-field-extension':'New actual degree343 eta isogeny gives a K-cyclic six-direction seed reduction with explicit simultaneous three L-linear reconstruction. All-powers divisor/isogeny/Fourier and product-dominated surfaces are exactly excluded as seed producers; all306 degree19 Fermat triples miss this type. CM15 has new explicit finite-bad-prime local stabilizers, with its separate surface/cycle and good-prime global guards.',
'compiler-definable-algebraization':'The actual algebraic eta map is obtained through the classical proper abelian-morphism theorem on the supplied lattice; it is not an effective general equation compiler. A new integral formal-coordinate conjugation retains full lower terms but leaves original global Simpson ideals/native coordinate maps open.',
'compiler-gale-higher-target-cycle-producer':'The source centering division is nonzero over C but not necessarily integral. New CM19 parity excludes the full divisor calculus as a mixed seed producer; the original stronger-target harmonic/Laurent correspondence and retained splitting remain literal missing maps.',
'compiler-genus2-jacobian-gluing':'Fresh primary inspection retains the actual separating sections, general stability, simple sheaves and rigidification. The actual genus2 three closure cycles still need their six/fifteen target/localization pairings and genus10 graph-action comparison. Existing C5 periods/Abel maps do not erase those original tests.',
'compiler-global-retained-choice':'New cohomological graph projectors deliberately preserve their rational and non-Chow-idempotence limits. Original full complement fibres, field/Artin/deck choices, ordered blowup semistable maps and physically marked native comparisons are independently tested and pending.',
'compiler-multi-rees-degeneration':'The exact source discrepancy-shifted all-functions order and oriented logCY/Fano transport were inspected. A proper family with integral central fibre and original nearby/weight/tail maps is still missing; the nonzero lim1 tower rejects upgrading finite comparisons to infinite solid/prismatic limits.',
'cubic329-planes-away-directrix':'The full QQ [0,1,3] chart and every inherited Hensel/ramified/residue family received literal prospective source/atlas queries. Source uniform all-scale Laurent guards reject automatic extension of finite exclusions. No new exact Groebner certificate, characteristic-zero plane or class residual was obtained.',
'hermitian-integral-saturation':'The primary rational Gram proof assumes actual spanning generator cycles and perfect pairings. It supplies no original integral Chow-to-numerical kernel or characteristic-zero lift; the existing determinant4 numerical evidence is input, while the new cyclic lattice index is another receiver.',
'hodge-cubic329-producer-growth':'The CM19 proof supplies an explicit conditional amplification on its own six-dimensional K-module, exposing the same need for an actual nonzero seed. The literal cubic still lacks an actual CH2 cycle with nonzero residual moduloQh2+QS; no source full-SO or CM theorem is imported.',
'hodge-cubic329-target-membership':'The six CM19 targets remain on C×B. Original cubic rational Hodge target certification, marking and span-membership must be carried out independently before any amplification; the prospective fullchart/source pass produced no such certificate.',
'hodge-kuga-satake-tensor':'The exact source full-even-Clifford, nonisotropic evaluation and rational quadratic-locus/nonzero-input conditions were retained. CM19 cyclicity is not a KS map or initial proper cycle; all prescribed rational tensor and target normalization remain missing.',
'poly-affine-period-compactification':'The actual marked C5 punctured-Jacobian square is input. Source boundary-homotopy-fibre hypotheses and the fresh rational-projector/infinite-limit hostiles preserve the separate original affine Fermat84/95, state/core/forcing and filtered compactification maps.',
'poly-snc-integral-weight-comparison':'The primary source explicitly retains residue, limiting monodromy and Tate/cohomological shifts. The new proper rational projector does not replace the original same-affine integral SNC map; full physical C5 marks remain supplied rather than reopened.',
'retained-splitting-parallel-transfer':'The source nonreduced alpha_p resolution keeps full derived maps and right-V/opposite-left conventions. The new exact lim1 tower rules out a finite-to-infinite shortcut. Original integral coefficient/local-system, complement, group/normal-state and native parallel maps remain explicit distinct producers.'}
parents=[]
for q in A['questions']:parents.append({**q,'actual_source_receiver_pass':parentpass[q['commitment_id']],'probe_ref':dict(manifest=pin(P/'written-reviewed-queries-v1.json.gz'),question_id='parent-'+q['commitment_id']),'full_parent_closed':False,'automatic_promotions':0})
pp=write('16-primary-parent-passes-v1.json',dict(parents=parents,count=16,automatic_promotions=0))
bindings=[];history=[]
for i,b in enumerate(A['incidences']):
 f=facets[find[b['facet_id']]];allg=guards(b['original_operative_row'],'/original');ctxrefs=[]
 for j,(ref,c)in enumerate(zip(b['all_context_refs'],b['complete_context_occurrences'])):
  gg=guards(c,f'/contexts/{j}');allg.extend(gg);hi=len(history);history.append(dict(index=hi,binding_index=i,document_pin=A['documents'][ref['document']],original_reference=ref,full_resolved_payload=c,full_guard_fields=gg));ctxrefs.append(hi)
 assert allg,(i,b['facet_id'])
 cid=b['commitment_id'];parent=next(q for q in A['questions']if q['commitment_id']==cid)if cid in parentpass else None
 bindings.append(dict(binding_index=i,commitment_id=cid,facet_id=b['facet_id'],original_operative_row=b['original_operative_row'],current_context=b['current_context'],complete_history_indices=ctxrefs,all_original_and_current_guards=allg,facet_pass_ref=dict(manifest=fp,json_pointer='/facets/'+str(find[b['facet_id']])),original_parent_question_ref=dict(b['literal_parent_question_record_ref'],document_pin=A['documents'][b['literal_parent_question_record_ref']['document']]),parent_specific_feedback=parentpass.get(cid,'Secondary parent binding: its exact original parent question/completion test and full current context remain required; this facet pass supplies no parent closure.'),literal_binding_query_ref=dict(manifest=pin(P/'physical-query-orders-v1.json.gz'),question_id=f'binding-{i}'),written_query_ref=dict(manifest=pin(P/'written-reviewed-queries-v1.json.gz'),question_id=f'binding-{i}'),question_proposal_probe_feedback=dict(question=b['original_operative_row']['remaining_operand'],prospective_proposal_ref=dict(manifest=pin(P/'question-proposal-v1.json.gz'),id=f'binding-{i}'),actual_probe=f['authored_prospective_test'],source_hypothesis_receiver_result=f['receiver_feedback'],exact_remaining_operand=b['current_context'].get('current_remaining_operand',b['original_operative_row']['remaining_operand']),changed_guard_or_producer=f['new_evidence'],no_parent_closure=True),status='pending-original-full-completion-test; scoped source/prospective/new-construction pass',automatic_promotions=0,native_ports=0))
hp=write('1432-paired-resolved-history-contexts-v1.json.gz',dict(contexts=history,count=len(history),null_convenience_guards_erase_nothing=True,resolved_guard_aliases=aliases,original_document_namespaces_retained=True,automatic_promotions=0));assert len(history)==1432
bp=write('609-literal-binding-passes-v1.json.gz',dict(bindings=bindings,count=len(bindings),history=hp,automatic_promotions=0));assert len(bindings)==609
actiontexts=[
'Original actual codimension2 input and nonzero cubic residual moduloV are still missing. New CM19 amplification has a proved K-cyclic orbit but explicitly assumes its own nonzero mixed seed; it supplies no cubic input.',
'Original full-SO/nonzero-algebraic-alpha guard was inspected in primary source. The CM19 field module has a different group and degree; a rational Hodge tensor cannot activate either amplification.',
'Original ordered smooth-center double-cover multiplicity and strict-transform rule remains necessary. Abelian parity and p-adic commutators neither construct a semistable model nor its cycle comparison.',
'Original source derived D(E_R), right-V and opposite-left conventions were read together with the nonreduced alpha_p counterexample. Full kernel/nilpotent maps remain required; the new lim1 tower also rejects infinite-limit collapse.',
'Original prescribed KS Clifford j_w and q(w,w) evaluation were retained. The new rational graph-polynomial projector is only a cohomological representative and supplies no actual initial KS correspondence.',
'Original moment source closed connected spin Hamiltonian Y, anti-symplectic involution and pi1 left inverse were checked. eta gives a different spin action with non-scalar metric; original brane/Novikov/continuation inputs remain missing.',
'Original admissible unipotent constant-Tate boundary complex has explicit evaluation/residue chain equation and degree/Tate shifts. The original Fermat integral full84 map is missing; the completed physical C5 periods remain a separate input.',
'Original fully supported ample boundary, discrepancy shifts and all-functions valuation inequalities were inspected. The current Fano ideal and SU lattice are different receivers, with no proper flat multi-Rees family supplied.',
'Original genus2 relative separating gluing uses general stability, simple sheaves and base-line-bundle rigidification. Actual six/fifteen localization and target pairing maps remain uncomputed, independently of the known C5 Jacobian.',
'Original Hermitian source needs actual finite-field generators, perfect pairing and rational Gram inversion. It proves no integral Chow-kernel result or characteristic-zero lift; existing determinant4 remains input.',
'Original centering formula uses the actual nontrivial generating character and complex denominator1−Echi. Integral cocycle, finite-cover and harmonic-target maps are still separate requirements; no rational coefficient cast discharges them.',
'Original actual CM field and complete conjugate-type balance were retained. New CM19 direct Fermat-quotient exclusion and one-seed orbit sharpen the producer question; neither applies a source2-power classification nor supplies the missing cross-cycle seed.'
]
reads0=read(P/'primary-reads-v1.json.gz');acts=[]
for i,(a,t)in enumerate(zip(A['source_actions'],actiontexts)):
 ord=a['inventory_ordinal'];cards=[r for r in reads0['original_action_cards']if r['GLOBAL_ordinal']==ord];spans=[j for j,r in enumerate(reads0['reads'])if any(u['question_id']=='GLOBAL-'+str(ord)for u in r['uses'])];assert cards and spans
 acts.append(dict(GLOBAL_ordinal=ord,full_literal_action=a,actual_new_source_receiver_pass=t,full_original_source_cards=cards,actual_primary_span_indices=spans,primary_read_manifest=pin(P/'primary-reads-v1.json.gz'),actual_written_query_ref=dict(manifest=pin(P/'written-reviewed-queries-v1.json.gz'),question_id='GLOBAL-'+str(ord)),all_original_guards_retained=True,actual_original_producer_supplied=False,automatic_promotions=0,native_ports=0))
ap=write('12-literal-GLOBAL-source-action-passes-v1.json',dict(actions=acts,count=12,ordinals=A['counts']['source_action_lane_ordinals'],automatic_promotions=0))
out=dict(schema='Theory376GeometryCoverage-v1',parents=16,operative_facets=205,operative_bindings=609,operative_contexts=1432,completed_local_inputs=A['completed_local_input_indices'],literal_source_actions=12,parents_receipt=pp,facets_receipt=fp,bindings_receipt=bp,history_receipt=hp,actions_receipt=ap,source_profiles=sp,guard_aliases_resolved=len(aliases),all_full_guards_consumed=True,all_original_parent_tests_pending=True,all15_hard_gates_open=True,automatic_promotions=0,native_ports=0)
write('coverage-v1.json',out);print(json.dumps({k:out[k]for k in ['parents','operative_facets','operative_bindings','operative_contexts','literal_source_actions','guard_aliases_resolved']}))
