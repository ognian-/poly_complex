from pathlib import Path
import json,gzip,hashlib,os,py_compile
ROOT=Path.cwd();P=Path(__file__).resolve().parent.relative_to(ROOT)
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':os.path.relpath(p,ROOT),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def load(p):return json.loads(gzip.decompress(Path(p).read_bytes())if str(p).endswith('.gz')else Path(p).read_bytes())
def save(n,z):
 p=P/n;b=(json.dumps(z,ensure_ascii=False,indent=2)+'\n').encode();b=gzip.compress(b,mtime=0)if n.endswith('.gz')else b
 if p.exists():assert p.read_bytes()==b,p
 else:p.write_bytes(b)
 return pin(p)
windows=[]
spec=[
('19','../poly-assist/sources/arxiv/2610.02987/source/chainext.tex',956,1010,['inverse','q8'],'An actual integral coboundary and marked basis are required; primitive integral projection and explicit doubled fillers supply new receiver data.'),
('8','../poly-assist/sources/arxiv/2609.37610/source/main.tex',195,245,['signed'],'Signed LEFT syzygies are implemented on the changed integral PBW complex; field division and global Groebner completeness are not transferred.'),
('OAI376','../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',145,285,['adder','physical'],'Literal seven recorder rules and inverse history are used by a new fixed arithmetic machine; original force is tested separately.'),
('conditional-dpp-2609.20556','../poly-assist/sources/arxiv/2609.20556v1/source/conditional_dpp.tex',283,313,['dpp'],'The full-row-rank conditional projection is evaluated on changed actual partitions and compared with the actual Markov history law.'),
('2609.14957v1-conditional-fibre-law','../poly-assist/sources/arxiv/2609.14957v1/source/main.tex',1390,1415,['dpp'],'Conditional fibre and Markov/DPP laws remain distinct; positive discrepancy is an exact source-receiver falsifier.'),
('2609.33826-integral-transfer','../poly-assist/sources/arxiv/2609.33826/source/S6_arxiv.tex',807,850,['quotient'],'Inverse transpose/transfer and integral image restrictions motivate actual degree2/3 quotient calculations; target degrees and markings are reconstructed.'),
('20','../poly-assist/sources/arxiv/2609.28677v1/source/H2-SL2.tex',172,245,['q8'],'The source requires its SL2 localization/amalgam hypotheses. Explicit Q8 coefficient cochains do not supply that filtered source identification.'),
('2609.21271v1-block-inversion','../poly-assist/sources/arxiv/2609.21271v1/source/schur-nco-bridge.tex',160,213,['memory'],'The block elimination retains its companion RHS. The unbounded cable domain and bounded off-diagonal hypotheses are established independently.'),
('2609.24951v1-polynomial-Shapiro','../poly-assist/sources/arxiv/2609.24951v1/source/higher_banach.tex',1265,1329,['building'],'Isometric Banach coefficients are implemented by actual incidence lattice embeddings. Polynomial-lattice and continuous-cochain hypotheses are still not met by the finite carrier.'),
('2609.27916-polarized-lattice','../poly-assist/sources/arxiv/2609.27916/source/tate_conjecture_all_powers_abelian_fourfolds.tex',1395,1465,['as3'],'Polarized integral gluing is checked at the actual model; the source abelian-fourfold receiver is not the genus-three curve. AS3 receives zero source implementation credit.'),
('2609.18454v1-normal-cone','../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex',534,552,['octic'],'The actual saturated ideal and nonreduced fibers are retained before any normal-cone or refined-Gysin pushforward.'),
('2609.18454v1-normal-cone','../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex',650,676,['octic'],'Different sections and embeddings can give different virtual classes; the degree8 slice and original length2/4 local receivers cannot be identified without a map.')]
for sid,f,a,b,fams,use in spec:
 text=Path(f).read_text().splitlines();assert len(text)>=b;windows.append({'source_id':sid,'source':pin(f),'lines':[a,b],'text':'\n'.join(text[a-1:b]),'changed_families':fams,'receiver_use':use,'reading_only_execution_credit':0})
save('source-read-windows-v1.json.gz',{'schema':'Theory412IntegralHistorySourceReadWindows-v1','windows':windows,'mirror_read_only':True,'automatic_promotions':0})
save('source-execution-attribution-v1.json',{'schema':'Theory412IntegralHistorySourceExecutionAttribution-v1','effort':pin(P/'effort-v1.json'),'protected_fraction':35/95,'attribution_qualification':'The octic family source association MS1908.03221v2 is an inherited Hodge consumer, not a normal-cone theorem. Its one new implementation unit is attributed to the exact2609.18454v1 refined-Gysin/normal-cone windows and independent original saturated-ideal calculation. The numerical source fraction is unchanged.','source_windows':pin(P/'source-read-windows-v1.json.gz'),'memory_credit':'Only2 of6 units count the source block/RHS adapter; unbounded domain, spectral memory and physical distinction are independent receiver mathematics.','building_credit':'Only2 of8 units count the isometric coefficient adapter; the polynomial Shapiro theorem itself is not applied to the finite building.','automatic_promotions':0})
save('additional-source-proposal-v1.json',{'schema':'Theory412IntegralHistoryAdditionalSourceProposal-v1','rows':[{'source_id':'2609.18454v1-normal-cone','source_pin':pin('../poly-assist/sources/arxiv/2609.18454v1/source/arxiv-with-exercises.tex'),'consumer_test_ordinals':[79],'new_execution':pin(P/'octic-saturation-overlap-v1.json'),'next_exact_probe':'Construct the original-coordinate map from the retained octic unit overlaps to the degree8 toric slice and compare the corresponding normal cones before assigning global exceptional labels.','guard':'Regular embedding, literal section/ambient scheme and nonreduced center must be retained.','automatic_promotions':0}],'root_adoption_required':True,'automatic_promotions':0})
for src,dst in [('theory411-search-current-v1.json','search-current-snapshot-v1.json'),('search-manual.md','search-manual-snapshot-v1.md')]:
 p=P/dst
 if p.exists():assert p.read_bytes()==Path(src).read_bytes()
 else:p.write_bytes(Path(src).read_bytes())
fams=load(P/'mathematical-families-v1.json')['families']
save('question-proposal-probe-feedback-v1.json',{'schema':'Theory412IntegralHistoryQuestionProposalProbeFeedback-v1','baseline':'07182a66fcb5303cf1746ae851e5e5b76b43e08d','opening_role':pin('campaign-code/theory412/opening-continuity/integral-history-portfolio-v1.json'),'searches':[pin(P/f)for f in ['search-cup-v1.json','search-octic-v1.json','search-source-v1.json']],'search_scope':'Current typed searches were used for cap/octic adapters and the higher-Banach surprise; they are not claimed as prospective searches for every mathematical family.','rows':[{'question':v['remaining'],'proposal':v['title'],'changed_probes':v['evidence'],'feedback':v['statement'],'guard':v['guards'],'next_probe':v['next_probe'],'automatic_promotions':0}for v in fams],'automatic_promotions':0})
save('candidate-service-proposal-v1.json',{'schema':'Theory412IntegralHistoryCandidateServiceProposal-v1','status':'ADVISORY-ONLY','service_id':'theory412-fixed-binary-adder-recorder','entrypoint':pin(P/'unbounded_adder_v1.py'),'request_schema':'Theory412BinaryAdderRequest-v1','request_fields':{'schema':'exact schema literal','left':'binary string length1..4096','right':'binary string length1..4096'},'response_schema':'Theory412BinaryAdderResponse-v1','public_command':'python -B campaign-code/theory412/integral-history/unbounded_adder_v1.py --input REQUEST.json','actual_public_validation':pin(P/'adder-public-cli-validation-v1.json'),'mathematical_boundary':'Fixed finite table computes every finite addition by induction. Public checked instances are bounded to4096-bit input. Recorder local steps and inverse rows are checked.','native_source_port':False,'native_composable':False,'physical_clock_identified':False,'root_adoption_required':True,'automatic_promotions':0})
# Validation verifies saved evidence and exact selectors; mathematical scripts have already run on changed inputs.
op=load('campaign-code/theory412/opening-continuity/integral-history-portfolio-v1.json');ci=op['complete_inputs'];records=load(P/'proposed-records-v1.json')['records'];assert [r['ordinal']for r in records]==op['ordinal_list'];assert len(records)==33
lit=load(P/'literal-facet-handoff-v1.json.gz')['rows'];mandatory=op['literal_binding_obligations']['mandatory_literal_binding_indices'];assert [r['current_array_index']for r in lit]==mandatory;assert len(lit)==1818
ctx=load(ci['complete_context_inventory']['path'])['contexts'];assert len(ctx)==5353
for r in lit:
 for j in r['all_context_indices']:
  assert ctx[j]['commitment_id']==r['commitment_id'] and ctx[j]['facet_id']==r['facet_id'],(r['current_array_index'],j)
 assert not r['pending_peer_pins'] and not r['full_parent_closed']
disc=load(P/'discovery-consumer-probes-v1.json.gz')['rows'];pairs={(r['discovery_id'],r['consumer_test_ordinal'])for r in disc};want={(r['discovery_id'],r['consumer_test_ordinal'])for r in op['complete_current_discovery_consumers']};assert len(want)==1249 and want<=pairs and len(disc)==len(pairs)
seen={};checked=0
def checkpins(x):
 global checked
 if isinstance(x,dict):
  if set(x)=={'path','bytes','sha256'}:
   assert not Path(x['path']).is_absolute();s=x['path']
   if s not in seen:seen[s]=pin(s)
   if x!=seen[s]:
    rec=load(P/'peer-pin-reconciliation-v1.json');h=rec['historical_input_identity']
    assert s==h['path'] and x['bytes']==h['historical_bytes'] and x['sha256']==h['historical_sha256'] and rec['all_mathematical_output_fields_identical'],s
   checked+=1
  else:
   for v in x.values():checkpins(v)
 elif isinstance(x,list):
  for v in x:checkpins(v)
for p in P.glob('*v1.json*'):
 if p.name.startswith('search-'):continue
 checkpins(load(p))
outputs=sorted({x['path']for f in fams for x in f['evidence']if x['path'].startswith(str(P))and x['path'].endswith(('.json','.json.gz'))})
mathchecks=[]
for f in outputs:
 d=load(f)
 if f.endswith('work2-dual-release-v1.json'):
  assert d['actual_first_wall_global'] and len(d['all_sector_duals'])==81 and len(d['all80_secondary_gaps'])==80
 else:assert d['status']=='PASS',f
 mathchecks.append({'output':pin(f),'status':'PASS'})
for p in P.glob('*.py'):compile(p.read_text(),str(p),'exec')
assert load(P/'effort-v1.json')['paper_to_execution_fraction']>=.35
validation=save('validation-v1.json',{'schema':'Theory412IntegralHistoryValidation-v1','status':'PASS','advisory_only':True,'records':33,'literal_rows':1818,'literal_variants':481,'global_context_inventory':5353,'source_consumers':222,'mandatory_discovery_pairs':1249,'all_discovery_pairs':1778,'historical_peer_only_rows':35,'pending_peers':0,'exact_pin_occurrences_checked':checked,'distinct_exact_pins_checked':len(seen),'explicit_historical_pin_reconciliations':1,'mathematical_saved_output_checks':mathchecks,'source_effort_fraction':35/95,'public_service_changed_cases':3,'public_service_hostile_cases':3,'fixed_source_table_cases':54,'all_python_sources_compile':True,'formal_kernel_proof':False,'new_native_ports':0,'whole_parent_closures':0,'automatic_promotions':0})
roles={'peer_input_reconciliation':'peer-pin-reconciliation-v1.json','mixed_glue_current_input':'mixed-elliptic-glue-v2.json','records':'proposed-records-v1.json','record_role_map':'record-role-map-v1.json','proof':'derivations-v1.md','per_test_passes':'per-test-passes-v1.json','literal_owned_and_watched':'literal-facet-handoff-v1.json.gz','literal_variants':'literal-variant-passes-v1.json.gz','source_consumers':'source-consumer-passes-v1.json','discovery_consumers':'discovery-consumer-probes-v1.json.gz','new_questions':'new-question-proposals-v1.json','new_source_followups':'new-source-followups-v1.json','additional_source_proposal':'additional-source-proposal-v1.json','source_reads':'source-read-windows-v1.json.gz','source_effort_qualification':'source-execution-attribution-v1.json','successor_tests':'successor-tests-v1.json','mathematical_families':'mathematical-families-v1.json','effort':'effort-v1.json','current_producers':'current-producer-comparisons-v1.json','coverage_validation':'coverage-validation-v1.json','validation':'validation-v1.json','candidate_service':'candidate-service-proposal-v1.json','question_proposal_probe_feedback':'question-proposal-probe-feedback-v1.json','search_config_snapshot':'search-current-snapshot-v1.json','search_manual_snapshot':'search-manual-snapshot-v1.md'}
artifacts=[pin(p)for p in sorted(P.iterdir())if p.is_file()and p.name not in ['advisory-packet-v1.json','seal-v1.json']]
assert all(x['bytes']<100000000 for x in artifacts)
seal=save('seal-v1.json',{'schema':'Theory412IntegralHistorySeal-v1','status':'SEALED-ADVISORY','baseline_commit':'07182a66fcb5303cf1746ae851e5e5b76b43e08d','artifacts':artifacts,'all_paths_repository_relative':True,'automatic_promotions':0})
packet=save('advisory-packet-v1.json',{'schema':'Theory412IntegralHistoryAdvisoryPacket-v1','version':1,'status':'PASS-SEALED-ADVISORY','role':'integral-history','baseline_commit':'07182a66fcb5303cf1746ae851e5e5b76b43e08d','assigned_ordinals':op['ordinal_list'],'opening_role':pin('campaign-code/theory412/opening-continuity/integral-history-portfolio-v1.json'),'root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,'records':pin(P/'proposed-records-v1.json'),'proof':pin(P/'derivations-v1.md'),'artifact_roles':{k:pin(P/v)for k,v in roles.items()},'seal':seal,'current_qualifications':ci['mandatory_current_receiver_qualifications'],'coverage':load(P/'coverage-validation-v1.json'),'mathematical_authority':'Written proofs, exact computation and one separately callable candidate service; no native composition, formal kernel proof or broad closure.','source_effort':{'estimated_substantive_units':95,'paper_to_execution_units':35,'fraction':35/95,'qualification':pin(P/'source-execution-attribution-v1.json')},'recurrent_lane_roles':{'blind_halo':'Fresh root-frozen packet consumed before corpus intake; this role is postblind exact-source/atlas-adapter/historical-reopening.','corpus':'Read-only pinned corpus and exact original source windows with changed implementations.','surprise':'Current typed search exposed higher-Banach isometric-coefficient hypotheses; actual building Hilbert adapter and exact state guard retained.','trajectory':'Root-owned recurrent trajectory lane; changed outputs and hostiles are available as one family per mathematical mechanism, zero training/promotion authority here.'},'pending_peer_pins':[],'new_whole_binding_closures':0,'new_native_ports':0,'strongest_successor':'Original Q8 total lifts and periodic orientation; point-set175 inverse/remaining cup attachments; next Work2 wall/fan; actual AS3 crystalline reconstruction; named Eplus2torsion graph and geometric higher markings; native source arithmetic/analytic composition and physical domain/common clock.'})
print(json.dumps(packet))
