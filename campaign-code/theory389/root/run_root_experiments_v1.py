"""Changed receivers and hostile controls for the new finite mechanisms."""
from pathlib import Path
import json,sys,copy,hashlib
from sage.all import QQ,matrix
from cantor_chain_service_v1 import execute as cantor
from chain_composition_service_v1 import execute as correction
from nonproduct_scale_service_v1 import execute as nonproduct
from walsh_fold_service_v1 import execute as walsh

ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory388/root'))
from run_chain_optimization_v1 import source_instance

def write(path,data):
    p=OUT/path;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,sort_keys=True,indent=2)+'\n')
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

def read(path):return json.loads((ROOT/path).read_text())

def main():
    tests=[]
    def run(name,fn,z,rejected=False):
        inp=write('new-experiments/'+name+'-input-v1.json',z)
        try:r=fn(z)
        except ValueError as e:
            assert rejected,str(e);r=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
        else:assert not rejected,name
        tests.append(dict(id=name,input=inp,output=write('new-experiments/'+name+'-output-v1.json',r),expected='guard-rejected' if rejected else 'checked'))
        return r
    c=dict(schema='RetainedCantorChainInput-v1',depth=2,coefficient='Q',retained_detail=True)
    for n in [2,5]:run('cantor-depth'+str(n),cantor,dict(c,depth=n))
    for key,value in [('depth',True),('coefficient','Z'),('retained_detail',False)]:run('cantor-hostile-'+key,cantor,dict(c,**{key:value}),True)
    z=read('campaign-code/theory389/root/chain-examples/cube-stage3-input-v1.json')
    original=read('campaign-code/theory388/root/chain-examples/stage3-global-output-v1.json')
    actual=run('composition-cube-third',correction,z)
    assert actual['optimal_section']==original['optimal_chain_section'] and QQ(actual['energy_gap'])>0
    other=copy.deepcopy(z);other['feasible_section']=read('campaign-code/theory388/root/chain-examples/stage3-global-input-v1.json')['inclusion']
    fresh=run('composition-different-feasible-section',correction,other)
    assert fresh['optimal_section']==actual['optimal_section']
    irrelevant=copy.deepcopy(other);irrelevant['metric'][0][0]=str(QQ(irrelevant['metric'][0][0])+1)
    assert run('composition-fixed-degree0-metric',correction,irrelevant)['optimal_section']==actual['optimal_section']
    altered=copy.deepcopy(other);altered['metric'][8][8]=str(QQ(altered['metric'][8][8])+1)
    changed=run('composition-changed-metric',correction,altered)
    assert changed['optimal_section']!=actual['optimal_section']
    shifted=copy.deepcopy(altered);shifted['degrees']=[k+2 for k in shifted['degrees']];shifted['small_degrees']=[k+2 for k in shifted['small_degrees']]
    assert run('composition-changed-grading',correction,shifted)['optimal_section']==changed['optimal_section']
    hostile=copy.deepcopy(z);hostile['feasible_section'][0][0]=str(QQ(hostile['feasible_section'][0][0])+1)
    run('composition-infeasible-hostile',correction,hostile,True)
    blind=read('campaign-code/theory389/blind/surprise/positivity-input-v1.json')
    s={k:blind[k] for k in ['degrees','small_degrees','boundary','small_boundary','metric','projection']}
    s.update(schema='ChainCompositionCorrectionInput-v1',feasible_section=blind['inclusion'])
    negative=run('composition-positive-input-negative-optimum',correction,s)
    assert negative['input_entrywise_nonnegative'] and not negative['output_entrywise_nonnegative']
    n=dict(schema='NonproductScaleProbeInput-v1',carrier='gasket',level=0,tie_choice='first',metric_parameter='1/4')
    g0=run('gasket-level0-first',nonproduct,n)
    g2=run('gasket-level2-last',nonproduct,dict(n,level=2,tie_choice='last'))
    assert g0['result']['homology']['retained_new_H1']==3 and g2['result']['homology']['retained_new_H1']==27
    for t in ['0','-1/5']:run('torus-metric-'+t.replace('/','_'),nonproduct,dict(n,carrier='torus',metric_parameter=t))
    run('nonproduct-invalid-metric',nonproduct,dict(n,metric_parameter='1/3'),True)
    w=dict(schema='WalshRetainedFoldInput-v1',depth=4,coarse_amplitude='-1/3',detail_amplitude='1/4')
    wr=run('walsh-changed-depth-law',walsh,w);assert wr['child_entropy_hessian_at_zero']=='3/4'
    run('walsh-zero-density-hostile',walsh,dict(w,detail_amplitude='2/3'),True)
    sources=[source_instance([1,2,3,4,5],3,2),source_instance([1,1,2,3,5],2,4)]
    source_ref=write('source-schur-changed-instances-v1.json',dict(schema='Theory389SourceSchurChangedApplications-v1',source='2609.34751 exact pinned Proposition schur; no PDE transplant',instances=sources,scope='Changed dimension/p and curvature operands of the source constrained form; homogeneous-tangent projection is independently derived.',automatic_promotions=0))
    summary=write('root-experiment-validation-v1.json',dict(schema='Theory389RootExactExperimentValidation-v1',status='PASS',tests=tests,source_changed_instances=source_ref,automatic_promotions=0,no_broad_parent_closed=True))
    print(json.dumps(dict(summary=summary,tests=len(tests),sources=2)))

if __name__=='__main__':main()
