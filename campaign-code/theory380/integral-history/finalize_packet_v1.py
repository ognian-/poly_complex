from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).resolve().parent;R=D.parents[2]
def load(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,x):(D/n).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
records=load(D/'candidate-records-v1.json');reads=load(D/'source-reread-v1.json.gz')
falsifiers=['At(1/2,1/2) force theoldzero-integersector radius1/14; theexplicit switchedJ attains1/16. Verify every324 equation andglobal integersector loweralternative.','Reverse a Koszul unshuffle sign or omit odd-power character transport; anactual nonzero defect must fail thedisplayed fullcochain identity.','Check allthree faces ofeach selectedcycle, rank6 inweighted associativecoordinates andall102face identities; noH2claimaboveweight7.','Eraseoldx from(0,1),(1,1), or confuseJacobian1withmetricidentity; nextcoordinates12versus11andLaplacian24refute thefalse comparison.','ForM[[1,1],[0,1]], beta−1/2 cannotvanishwithintegralbeta although thegroupmapis anautomorphism.','Demand unitSmith invariants andrank equality for everynewintegraldifferential; rationalrank alone cannotcertify saturatedkernel.','Use aclass withnoactualintegral dualsection orroundwithoutties; sourcehypothesis andsamecoboundary/normboundmust becheckedon theliteralmarkedcomplex.']
for r,o,f in zip(records,[19,18,32,27,26,8,19],falsifiers):
 source=next(s for s in reads if s['ordinal']==o);r['source_anchors']=[{k:v for k,v in s.items()if k!='text'}for s in source['spans']];r['source_theorem_imported']=False;r['cheapest_falsifier']=f;r['search_provenance']=pin(D/'before-construction-question-freeze-v1.json');r['root_adjudicated']=False
# The two proofs rely on source-scoped comparison ideas but source generaltheorems
# are not used to bootstrap receiver authority.
dump('candidate-records-v1.json',records)
chron=load(D/'question-proposal-probe-feedback-v1.json');chron['after_discovery_actual_search']=pin(D/'after-discovery-search-feedback-v1.json');dump('question-proposal-probe-feedback-v1.json',chron)
cov=load(D/'coverage-receipt-v1.json');assert(cov['parents'],cov['facets'],cov['bindings'],cov['literal_source_actions'])==(30,260,753,22)
# Check all pinned primary andsupplemental evidence remainedimmutable.
seals=[]
for n in['primary-seal-v1.json','supplemental-exterior-seal-v1.json']:
 z=load(D/n)
 for p in z['files']:
  b=(R/p['path']).read_bytes();assert len(b)==p['bytes']and hashlib.sha256(b).hexdigest()==p['sha256'],p['path']
 seals.append(pin(D/n))
dump('advisory-v1.json',dict(schema='Theory380IntegralHistoryAdvisory-v1',baseline='927604fea',root_adjudicated=False,automatic_promotions=0,primary_seals=seals,candidates=pin(D/'candidate-records-v1.json'),proposed_services=pin(D/'proposed-service-specs-v1.json'),public_cli_tests=pin(D/'public-cli-tests-v1.json'),coverage=pin(D/'coverage-receipt-v1.json'),source_actions=pin(D/'all22-source-action-probes-v1.json.gz'),proofs=[pin(D/n)for n in['primary-proofs-v1.md','integral-exterior-proof-v1.md','quantitative-correction-proof-v1.md']],question_proposal_probe_feedback=pin(D/'question-proposal-probe-feedback-v1.json'),whole_facet_closure_audit=pin(D/'whole-facet-closure-audit-v1.json'),candidate_count=len(records),checked_service_candidates=3,new_native_ports=0,estimated_substantive_units=5,estimated_protected_execution_units=3,whole_parent_closures_proposed=0,whole_facet_closures_proposed=0,all23_source_action_completed=False,limitations='Originalregisteredremainingoperands are retained in everybinding; scopednewreceivers and finiteweight/phase/module constructions do not close broaderparents. Rootreview required.',handoff=pin(D/'HANDOFF.md')))
files=[q for q in D.iterdir()if q.is_file()and q.name!='final-seal-v1.json'];assert max(q.stat().st_size for q in files)<100000000
dump('final-seal-v1.json',dict(schema='Theory380IntegralHistoryFinalSeal-v1',frozen_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=[pin(q)for q in sorted(files)],file_count=len(files),automatic_promotions=0,root_adjudicated=False));print('sealed',len(files),'candidates',len(records))
