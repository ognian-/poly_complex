from common_v1 import *
import subprocess,time,os
sys.path.insert(0,str(R/'apoly'));import policy_bound_search_393 as wrapper
view=Path('/home/ogi-agent/github/poly-complex-theory393-public-review-fe9f3b4f5ec5')
checked=wrapper.verify(view)
config=read('search-current.json');assert config['policy_bound_native_search']['entrypoint']=='apoly/policy_bound_search_393.py'
assert config['policy_bound_native_search']['qualified_entrypoint']==pin('apoly/current_atlas_search_389.py')
base='campaign-code/theory394/integral-history/'
diag=read(base+'source23-stage-diagnosis-v1.json');stops=[r for r in diag['rows']if r['status']=='bounded-stop'];assert len(stops)==2 and all(r['budget_seconds']==60 and r['returncode']==-15 for r in stops)
profile=[json.loads(x)for x in (R/(base+'source-owner-stage-profile-stdout.txt')).read_text().splitlines()]
assert profile[0]['stage']=='wrapper-verified'
assert any(x.get('module')=='theory357_services.py'for x in profile)and any(x.get('module')=='theory359_services.py'for x in profile)
assert all(profile[i]['elapsed']<=profile[i+1]['elapsed']for i in range(len(profile)-1))
comparison=read(base+'source23-corrected-receiver-comparison-v1.json');summary=[]
for item in comparison['results']:
 probes=item['probes'];assert len(probes)==2 and all(p['guard_retained']for p in probes)
 for p in probes:
  if p.get('output'):
   out=p['output'];assert out['automatic_promotions']==0 and not out['native_source_port']
 summary.append(dict(question=item['question_id'],policy=item['policy'],records=[p['record_id']for p in probes],actual_service_calls=sum(bool(p['actual_subprocess'])for p in probes),exact_receiver_probes=2,service_actions=[p['eligible_service']for p in probes if p['eligible_service']],statuses=[p['status']for p in probes]))
assert sum(x['actual_service_calls']for x in summary if x['policy']=='qualified-literal-overlap')==4
assert sum(x['actual_service_calls']for x in summary if x['policy']=='fixed-statement-IDF')==7
# This run exercises the live-root rejection; authorized view verification is
# read-only. The already measured 60-second slow query is not replayed as ritual.
command=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory393-search-current-v2.json','query','finite changed boundary transfer','--limit','1']
start=time.monotonic();p=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=30,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'));elapsed=time.monotonic()-start
assert p.returncode==2 and json.loads(p.stderr)['reason']=='changed reviewed source AGENTS.md',(p.returncode,p.stdout,p.stderr)
run=dict(argv=command,returncode=p.returncode,seconds=elapsed,stdout=p.stdout,stderr=p.stderr)
save('policy-runtime-v1.json',dict(schema='Theory394PolicyRuntimeReview-v1',status='PASS',current_wrapper=pin('apoly/policy_bound_search_393.py'),current_frontend=pin('apoly/current_atlas_search_389.py'),configuration=pin('search-current.json'),authorized_view=str(view),authorized_view_verify_result=checked,live_root_guard=run,source23_diagnosis=pin(base+'source23-stage-diagnosis-v1.json'),profile=pin(base+'source-owner-stage-profile-stdout.txt'),measured_source_stops=2,measured_stop_seconds=60,qualification='The two runs ended during execution with no completed query result. Entry timestamps show traversal through the real verifier stack, including357/358/359; they do not measure exclusive function costs. Neither a no-path theorem nor attribution to one verifier is justified.',old_wrapper_not_current=True,automatic_promotions=0))
save('source23-independent-review-v1.json',dict(schema='Theory394Source23IndependentReview-v1',status='PASS-WITH-QUALIFICATIONS',primary=pin(base+'source23-corrected-receiver-comparison-v1.json'),questions=pin(base+'source23-unseen-questions-v1.json'),summary=summary,mathematical_relevance=dict(return_cylinders='Both policies retrieve a correctly bound conditional Laplacian. IDF retrieves two records pointing to the same service: two successful calls are one mathematical family, not two independent discoveries.',dpp='Exact cell conditioning is relevant; the boolean hostile is found by IDF but absent from literal top2. The returned DPP law and chain commutator remain separate obligations.',periods='Both policies retrieve partial Work2 records; the393 wall record is more current than the392 IDF hit. No missing KKT face is executed.',galois='Both policies retrieve source-scoped prior records; the394 actual uniform action is newly supplied and must replace only that old missing clause, while the full Roos/c0 map remains open.',signed_cup='Literal overlap retrieves the signed power/coherence family. IDF instead retrieves contact Nielsen moves and CM11 divisor metadata: these do not supply the requested signed character/cup-homotopy adapter. This is a concrete relevance regression, so default promotion is not justified.'),budget_qualification='Both allocate and use16 exact receiver/action probes; actual mathematical subprocess counts are4 versus7. They are not an equal-actual-service-call efficacy experiment. Duplicate service links remain companions.',family_qualification='The primary label effective_independent_question_families=4 is not a statistical ESS. There are8 questions, two executed service families, and three further written topics (periods,Galois,signed cup); trainingESS=0. Same-family hostile and parameter cases do not count independently.',holdout_qualification='Questions were frozen before retrieval but the author knew the families. Version separation and lineage labels are not genuine unseen-family training holdouts.',successor='Retain signed-cup relevance regression, literal/statement policy alternatives, correct current receiver bindings, and source-owner execution-budget diagnosis. Add separately frozen beta-ratio and finite-transfer family questions with actual exact adapters before any learned-policy claim.',automatic_promotions=0,source_action_closed=False))
print('PASS source23 independent review and live-root guard',p.returncode)
