"""Frozen frontier questions and instrumented cold source materialization."""
import cProfile,pstats,time,json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory295_live_search_current import AtlasObjectBoundSearch,CURRENT

def main():
    plan=json.loads((ROOT/'theory296-search-questions.json').read_text())
    t=time.perf_counter();live=AtlasObjectBoundSearch(use_catalogue=False)
    init=time.perf_counter()-t;prof=cProfile.Profile();rows=[]
    for j,q in enumerate(plan['questions']):
        t=time.perf_counter()
        if j==0:prof.enable()
        answer=live.source.query(q['text'],limit=4)
        if j==0:prof.disable()
        rows.append({'question':q,'result':answer,'seconds':time.perf_counter()-t})
        print(q['id'],rows[-1]['seconds'],flush=True)
    live.close();stats=pstats.Stats(prof)
    top=[]
    for (path,line,fn),(cc,nc,tt,ct,callers) in sorted(stats.stats.items(),key=lambda x:-x[1][3])[:25]:
        top.append({'path':path,'line':line,'function':fn,'primitive_calls':cc,'calls':nc,'self_seconds':tt,'cumulative_seconds':ct})
    install('theory296-source-probes.json',json_data({'schema':'Theory296SourceProfile-v1',
      'question_pin':file_sha(ROOT/'theory296-search-questions.json'),'data':CURRENT,
      'initialization_seconds':init,'queries':rows,'cold_profile':top,
      'profiling_overhead_present':True,'not_a_statistical_speedup_claim':True,
      'source_port_bindings':0,'automatic_promotions':0}))
if __name__=='__main__':main()
