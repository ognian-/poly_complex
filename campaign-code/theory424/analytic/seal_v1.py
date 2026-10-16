from pathlib import Path
exec(Path(__file__).with_name('make_records_v1.py').read_text().split('M={}')[0])
import datetime
now=datetime.datetime.now(datetime.timezone.utc).isoformat();donors=[]
for p,scope in [('campaign-code/theory424/root/ns-sphere-monodromy-output-v4.json','Actual36-sheet sphere monodromy gives a degree36 geometric C49 cover and certified loops, not a49x98 period matrix.'),('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json','Actual192-vertex ribbon cellulation gives integral torsionfree H1 rank98, deck invariant/coinvariant ranks2 and coinvariant3torsion. This supplies a new cycle basis operand, not original24/134 marking.'),('campaign-code/theory424/root/octic-unit-monodromy-output-v1.json','Actual rational fourfold unit rank900 is a receiver-specific global transfer; curve graphSmith data is not fourfoldintegralSmith.'),('campaign-code/theory424/root/octic-projector-cancellation-output-v1.json','Actual12fold verticalcones cancel under64lineactions before1024projector; horizontalcycle andoriginal24comparisonremain.'),('campaign-code/theory424/integral-history/building-orbit-cylinder-v1.json','ActualsuspendedZcarrier admitsnoncompactshift; noforgettingsliceandnoinvariantnormalprobability. DistinctfromourunitalfreegroupboundaryAF.')]:
 body=read(p);donors.append(dict(source=pin(p),actual_body_sha256=hashlib.sha256(json.dumps(body,sort_keys=True).encode()).hexdigest(),receiver_local_consumption=scope,authority='currentpeeradvisory;rootandindependentreviewpending',new_own_execution_credit=0))
save('current-donor-consumption-v1.json',dict(schema='Theory424AnalyticCurrentDonors-v1',rows=donors,root_unit_proof=pin('campaign-code/theory424/root/octic-unit-derivation-v1.md'),automatic_promotions=0))
# Pin and validate allownedJSON structures, including exact external references. Source/html files arehashednotexecuted.
errors=[];pins={};ptrs=0
_pc={};_base_pin=pin
def actual(p):
 p=str(p);st=Path(p).stat();key=(p,st.st_size,st.st_mtime_ns)
 if key not in _pc:_pc[key]=_base_pin(p)
 return _pc[key]
pin=actual
def walk(x):
 global ptrs
 if isinstance(x,dict):
  if 'path'in x and'sha256'in x and isinstance(x['path'],str):
   p=x['path']
   try:
    a=actual(p);assert a['sha256']==x['sha256'];assert 'bytes'not in x or a['bytes']==x['bytes'];pins[p]=a
   except Exception as e:errors.append(dict(path=p,error=str(e)))
  if 'manifest'in x and'json_pointer'in x:
   try:deref(x);ptrs+=1
   except Exception as e:errors.append(dict(pointer=x,error=str(e)))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in sorted(D.glob('*.json'))+sorted(D.glob('*.json.gz')):
 if p.name not in ['seal-v1.json','advisory-v1.json','reference-validation-v1.json']:walk(read(p))
assert not errors,errors[:5]
files=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.name not in ['seal-v1.json','advisory-v1.json','reference-validation-v1.json']];assert all(p.stat().st_size<100000000 for p in files)
save('reference-validation-v1.json',dict(schema='Theory424AnalyticReferences-v1',status='PASS',unique_referenced_files=len(pins),pointer_checks=ptrs,owned_files=len(files),max_owned_bytes=max(p.stat().st_size for p in files),all_below_github100MB=True,errors=[],automatic_promotions=0))
coverage=read(D/'coverage-v1.json');eff=read(D/'effort-v1.json');cons=['literal-results-v1.json.gz','peer-only-owned-results-v1.json','discovery-consumer-results-v1.json.gz','source-action-results-v1.json','discussion-consumer-results-v1.json','current-qualification-consumers-v1.json','new-discovery-questions-v1.json','new-source-followups-v1.json','current-donor-consumption-v1.json']
advisory=dict(schema='Theory424AnalyticAdvisory-v1',status='FROZEN-MATHEMATICS-ADVISORY-ROOT-JOINS-AND-REVIEW-REQUIRED',baseline='4c415ec71',records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'derivations-v1.md'),coverage=coverage,consumer_views={p:pin(D/p)for p in cons},query_manifest=pin(D/'discovery-query-manifest-v1.json'),prospective_questions=pin(D/'prospective-questions-v1.json'),prospective_feedback=pin(D/'discovery-feedback-v1.json'),source_reads=[pin(D/'source-read-receipts-v1.json'),pin(D/'sources/primary-retrieval-v1.json')],conditioned_halo=pin(D/'conditioned-halo-surprise-v1.json'),candidate_contracts=pin(D/'candidate-contracts-v1.json'),public_checks=pin(D/'public-checks-v1.json'),effort=pin(D/'effort-v1.json'),validation=pin(D/'reference-validation-v1.json'),root_handoff='Root explicitly authorized sealing ownmath while it completes pendingroot/geometry/runtime peerjoins. All provisional missing peer joins reported in coverage are not counted complete. finish_own_v1.py can createa reviewedlaterappendonlyversion aftercurrentrecordsarefrozen; do not overwrite thissealedv1.',strongest_results=['ActualocticellipticandtwoPrymGamma/Beta periods withclosedgenericcycles, singularscaling andstrictsamecostHaarL2detailgain.','Finiteentropy normal-statecontinuityatalltimes anduniformconditionalentropytruncation, withanexplicitunboundednormalinput.','ActualheadminimalStinespringdilations, PF/D² preservationandprecisecableboundary.','UnitalamenableAFboundaryextensionwithunitaloriginalinclusion andobstructedequivariantnormalizedreturn.','ExactWittrootdepthandclassicalPDgate; sixnewselectedGamma lawseparators.','All54conditionalpopulationcoordinatesprobed; actualNPTquotientimproved.','Originalphysicalc0branchobstructed; genuinelynonpowerfourjetsremaincompatible.'],remaining='Original24/134/geometricmarking, full49x98periodmatrix, earlyentropyAC/infiniteancilla/sharpMLSI, actualcableandphysicaliidclock, originalAFselfaction, fullWitt/Nygaard/solid andglobalGammaobserver/physicalflowquestionsremain. No broaderparentclosed.',formal=False,native_composable=False,full_parent_closures=0,root_adjudicated=False,automatic_promotions=0)
save('advisory-v1.json',advisory)
files=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json']
save('seal-v1.json',dict(schema='Theory424AnalyticSeal-v1',sealed_utc=now,files=[pin(p)for p in sorted(files)],immutable_math=True,root_peer_join_completion_separate=True,automatic_promotions=0));print('SEALED',len(files),'refs',len(pins),'pointers',ptrs,'effort',eff['substantive_estimated_agent_minutes'],eff['protected_source_to_execution_estimated_agent_minutes'])
