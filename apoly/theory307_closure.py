"""Closure only after committed validation; no history rewriting."""
import json,re,subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def close():
    v=read('theory307-validation.json');pub=read('theory307-publication.json')
    for p in [v[k] for k in ('publication','mathematics_tests','sage_tests','formal','policy','blind_receipt')]+v['commands']+v['independent_reviews']:
        assert p==pin(p['path']),p
    assert read('theory307-tests.json')['tests']==27
    assert read('theory307-sage-tests.json')['test_count']==8
    formal=read('theory307-formal.json');assert formal['compile']['exit_code']==0 and 'sorryAx' not in formal['compile']['stdout']
    assert len(v['commands'])==8 and len(v['independent_reviews'])==5
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    assert subprocess.check_output(['git','show',head+':theory307-validation.json'],cwd=ROOT)==(ROOT/'theory307-validation.json').read_bytes()
    names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
    def selected(p):
        if p=='theory307-closure.json' or '__pycache__' in p:return False
        if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
        if any(x in p for x in ('theory307','Theory307','t307-')):return True
        m=re.fullmatch(r'work-(\d+)\.md',p);return bool(m and 40093<=int(m[1])<=40111)
    pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
    assert sum(bool(re.fullmatch(r'work-\d+\.md',p['path'])) for p in pins)==19
    install('theory307-closure.json',json_data({'schema':'Theory307Closure-v1','baseline_commit':read('theory307-baseline.json')['commit'],
      'planning_commit':'817841a7e','mathematics_commit':'b8fb651b9','validated_publication_commit':head,
      'work_range':[40093,40111],'evidence_pins':pins,'publication':pub,'Python_tests':27,'Sage_tests':8,'Lean_kernels':6,'CLI_checks':8,
      'recurring_lanes':{'blind':'fresh four-client','corpus':'read-only primary/adapter/orthogonal','review':'five reports plus source audit',
        'trajectory':'four dependent families; readiness closed','training':'intentional no-op','AC':'no legal-move trigger; no-op'},
      'remaining':['graph-average Chow comparison','rank127 residual and63 zero-tail directions','native cellular coupling','all15 broad gates'],
      'authority':'separate written proofs, source premises, exact checks and ring kernels','successor':'theory307-successor-seed.md',
      'all_required_bounded_work_complete':True,'automatic_promotions':0}))
    print('PASS Theory307 closure',len(pins),'pins')
if __name__=='__main__':close()
