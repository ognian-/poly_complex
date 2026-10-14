"""Prospective source-local retrieval probes; no source reading or execution credit."""
from support_v1 import *

def freeze():
    specs=[
      ('MS1908.03221v2','Movasati Sertoz period reconstruction projective ideal marking','Period constraints must be connected to actual equations with containment, dimension, multiplicity and full marked class. A supplied geometric marking cannot recognize an original Pham class.'),
      ('CPS2104.05576v1','CPS annihilator Hilbert Burch curve surface reconstruction','The reviewed curve-in-surface reconstruction criterion cannot be applied to arbitrary codimension-two fourfold cycles. Actual Hilbert-Burch/resolution hypotheses and degree bounds remain receiver-local.'),
      ('DFV2112.14818v2','fake linear Fermat quartic annihilator containment octic','A period annihilator may resemble a geometric linear ideal without its plane lying in the hypersurface. The degree4 counterexample does not refute the degree8 relative-existence theorem.')]
    save('source-query-suite-v1.json',dict(schema='Theory404SourceQuerySuite-v1',automatic_promotions=0,configuration=pin(CFG),manual=pin(MANUAL),frozen_before_execution=True,rows=[dict(source_id=s,source_kind='supplemental',consumer_test_ordinal=87,query=q,guard=g)for s,q,g in specs]))

def run():
    suite=read('source-query-suite-v1.json');rows=[]
    for i,c in enumerate(suite['rows']):
      cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config',CFG,'query',c['query'],'--reviewed-only','--limit','4']
      r=runcli(cmd,timeout=120);need(r['exit_code']==0,'Source query failed');v=r['stdout']['result']['reviewed_frontier'];ref=rawsave('source-query-'+str(i+1)+'-output-v1.json.gz',gzip.compress(core.canonical(r),mtime=0))
      rows.append(dict(c,query_result=ref,top_ids=[x['id']for x in v['matches']],eligible_records=v['eligible_records'],receiver_local_statement='The fresh query exposes the listed exact current403 rows. The current full40 contract has been independently dispatched on changed signed conic and graph coordinates and full-residual hostiles; its required geometric marking, field and sign remain explicit. The source guard is retained rather than promoted from keyword overlap.',remaining_marked_source_receiver_input=c['guard']+' After404 publication repeat the same source query and inspect whether the new exact constructor contract is reachable. Full original marked reconstruction remains open.',next_receiver_probe='Repeat this frozen query after publication and inspect full receiver guards and actual service endpoint; exact source-specific degree and resolution hypotheses remain required.',original_source_predicate_closed=False,source_specific_original_question_preserved=True,independent_execution_credit=0,fresh_source_body_read=False,authority='Prospective retrieval and runtime co-consumption of pinned reviewed source statements; not an independent new paper mechanism.',evidence=[pin('campaign-code/theory403/geometry/source-actions-v1.json'),pin('campaign-code/theory404/geometry/source-actions-v1.json'),pin(D/'runtime-results-v1.json'),pin(D/'candidate-service-contract-proposals-v1.json')],automatic_promotions=0));print(c['source_id'],rows[-1]['top_ids'],flush=True)
    save('source-consumer-passes-v1.json',dict(schema='Theory404RuntimeSourceConsumerPasses-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,rows=rows,source_query_suite=pin(D/'source-query-suite-v1.json'),protected_source_execution_credit=0))

if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
