import json,pathlib,hashlib,datetime
P=pathlib.Path(__file__).parent
canonical=lambda x:json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):p=P/n;assert not p.exists();p.write_bytes(canonical(x)+b'\n');return pin(p)
q=write('operative-baseline-and-descent-qualification-v1.json',dict(schema='Theory374GeometryAppendOnlyOperativeQualification-v1',previous_packet=pin(P/'advisory-packet-v1.json'),previous_seal=pin(P/'seal-v1.json'),actual_clean_Theory373_checkpoint='ef40bbad6f61bcc8d816ac22f93d6c10890672f4',Theory374_opening_commit='d375d919d909dba77ee36bda5bcfedb1f11d746a',baseline_label_correction='The v1 proof opening and packet call d375d919 a clean Theory373 baseline. Its actual git subject is research: open Theory374 with sealed blind bounds and complete receiver inventory. ef40bbad is the actual clean Theory373 checkpoint. Evidence pinned at d375d919 stays pinned; only the historical label is corrected.',root_git_subjects=['ef40bbad6f61bcc8d816ac22f93d6c10890672f4 research: record actual clean Theory373 checkpoint for consecutive continuation','d375d919d909dba77ee36bda5bcfedb1f11d746a research: open Theory374 with sealed blind bounds and complete receiver inventory'],facet_77_operating_qualification=dict(facet_id='t365-primitive-cyclotomic-genus3-question',old_row_bytes_preserved=pin(P/'authored-facet-tests-v1.tsv'),old_wording='rational support descent ... remain open',superseding_actual_new_input=pin(P/'CM19-six-support-rational-descent-v1.json'),current_scope='The exact E-split rational scalar-descent basis is now supplied for all six new CM19 exceptional supports. It remains distinct from an actual integral physical Betti marking, CH3 cycle algebraicity, original K7 four-slot producer, or standing-target/native correspondence/descent; those remain pending.'),all_broader_parents_pending=True,automatic_promotions=0,nativeports=0))
md='''# Operative qualifications to the frozen Theory374 geometry v1 packet

The actual clean Theory373 checkpoint is `ef40bbad6f61bcc8d816ac22f93d6c10890672f4`.
The separately pinned `d375d919d909dba77ee36bda5bcfedb1f11d746a` is the Theory374
opening commit. The v1 proof opening/packet mislabeled the latter as clean373;
this append-only qualification corrects that label while preserving frozen
pins, query chronology, evidence and old bytes.

Authored facet77's earlier residual wording about rational support descent is
superseded by the new exact six-vector E-split scalar-descent basis. That
rational Hodge-space computation is supplied. Actual integral physical Betti
marking, CH3 cycles, the original K7 four-slot producer, and standing-target or
native correspondence/descent remain pending. The type is primitive and the
receiver is a dimension9 abelian variety; no genus9 curve is supplied.

In the new CM19 descent record, residue automorphism exponent18 means
ζ19↦ζ19^18, or σ^9 for σ(ζ19)=ζ19². It is not cyclic shift18. H residue
exponents[1,7,11] correspond to σ-indices[0,6,12]. The exact ordered-wedge and
rational-basis proofs are unchanged. All81ones higher-extension vectors have
squared Euclidean norm81, and are primitive integral vectors; an unnamed
norm81 is not asserted.

All sixteen broader parents and all fifteen gates remain open. Root alone
adjudicates atlas/grammar/ledger changes; automatic promotions and native ports
remain zero. The final v2 packet carries the frozen v1 packet and both operative
qualifications rather than rewriting their historical evidence.
'''
p=P/'operative-qualifications-v1.md';assert not p.exists();p.write_text(md)
old=json.loads((P/'advisory-packet-v1.json').read_bytes());new=dict(old)
new.update(schema='Theory374GeometryFreshExactSourceAtlasAdapterAdvisory-v2',status='SEALED-ADVISORY-FOR-ROOT-WITH-OPERATIVE-QUALIFICATIONS',baseline_commit='ef40bbad6f61bcc8d816ac22f93d6c10890672f4',opening_commit='d375d919d909dba77ee36bda5bcfedb1f11d746a',previous_frozen_packet=pin(P/'advisory-packet-v1.json'),previous_frozen_seal=pin(P/'seal-v1.json'),operative_qualifications=q,operative_qualification_proof=pin(p))
new['qualifications']=old['qualifications']+[q];pp=write('advisory-packet-v2.json',new)
files=[pin(f)for f in sorted(P.iterdir())if f.is_file()and f.name not in ['seal-v2.json']]
# Explicitly check every prior sealed file remains unchanged.
prior=json.loads((P/'seal-v1.json').read_bytes());assert all(pin(r['path'])==r for r in prior['files'])
sp=write('seal-v2.json',dict(schema='Theory374GeometryAppendOnlyAdvisorySeal-v2',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),packet=pp,previous_seal=pin(P/'seal-v1.json'),previous_all55_file_pins_unchanged=True,operative_qualification=q,files=files,files_sha256=hashlib.sha256(canonical(files)).hexdigest(),full_broad_parents_closed=0,automatic_promotions=0,nativeports=0))
print(json.dumps(dict(status='SEALED-V2',seal=sp,files=len(files),all55priorfilepinsunchanged=True)))
