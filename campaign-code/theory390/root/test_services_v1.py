"""Public-candidate schema guards and changed exact mathematical instances."""
import copy
import json
from pathlib import Path
from positive_chain_service_v1 import execute as positive
from compression_metric_service_v1 import execute as compression
from cube_scale_service_v1 import execute as cube
OUT=Path(__file__).with_name('experiments')


def main():
    rows=[]
    def check(name,fn,z,reject=False):
        try:r=fn(z)
        except ValueError as e:
            assert reject,(name,str(e));r=dict(status='guard-rejected',reason=str(e))
        else:assert not reject,name
        rows.append(dict(id=name,input=z,output=r))
        return r
    c=json.loads((OUT/'compression-gasket-input-v1.json').read_text())
    check('compression-gasket-positive',compression,c)
    d=copy.deepcopy(c);d['metric'][0][1]='-1';d['metric'][1][0]='-1';d['metric'][1][1]='2'
    check('compression-gasket-changed-metric',compression,d)
    e=dict(schema='MetricCompressionDefectInput-v1',metric=[['2','0'],['0','3']],embedding=[['1'],['0']])
    assert check('compression-equality-block-hostile-to-strictness',compression,e)['equal_to_identity']
    for name,edit in [
        ('rank',lambda z:z.update(embedding=[['0'],['0']])),
        ('metric',lambda z:z.update(metric=[['0','0'],['0','3']])),
        ('boolean',lambda z:z['metric'][0].__setitem__(0,True)),
        ('unknown',lambda z:z.update(state='inferred'))]:
        h=copy.deepcopy(e);edit(h);check('compression-reject-'+name,compression,h,True)
    p=json.loads((OUT/'edge-input-v1.json').read_text())
    assert check('positive-edge-cone-control',positive,p)['positivity_energy_penalty']=='1'
    zero=dict(schema='PositiveChainSectionInput-v1',degrees=[0],small_degrees=[0],
              boundary=[['0']],small_boundary=[['0']],metric=[['2']],projection=[['1']],feasible_section=[['1']])
    check('positive-zero-tangent',positive,zero)
    impossible=dict(schema='PositiveChainSectionInput-v1', degrees=[0,0], small_degrees=[0,0],
                    boundary=[['0','0'],['0','0']], small_boundary=[['0','0'],['0','0']],
                    metric=[['1','0'],['0','1']], projection=[['3/4','1/4'],['1/4','3/4']],
                    feasible_section=[['3/2','-1/2'],['-1/2','3/2']])
    assert check('positive-unique-negative-section-infeasibility',positive,impossible)['infeasibility_proved']
    for name,edit in [
        ('nonstochastic',lambda z:(z.update(projection=[['2']]),z.update(feasible_section=[['1/2']]))),
        ('infeasible',lambda z:z.update(feasible_section=[['2']])),
        ('negative-metric',lambda z:z.update(metric=[['-1']])),
        ('bool-degree',lambda z:z.update(degrees=[False])),
        ('unknown',lambda z:z.update(native_realization=True))]:
        h=copy.deepcopy(zero);edit(h);check('positive-reject-'+name,positive,h,True)
    cubeinput=dict(schema='ActualCubeScaleInput-v1',axes=[0],origin=[0,0,0,0])
    assert check('cube-one-dimensional-changed',cube,cubeinput)['H0_image_index']==2
    for name,edit in [('unsorted',lambda z:z.update(axes=[2,1])),
                      ('duplicate',lambda z:z.update(axes=[0,0])),
                      ('boolean',lambda z:z.update(axes=[True])),
                      ('origin',lambda z:z.update(origin=[0,0,0,3])),
                      ('unknown',lambda z:z.update(metric='inferred'))]:
        h=copy.deepcopy(cubeinput);edit(h);check('cube-reject-'+name,cube,h,True)
    out=dict(schema='Theory390RootServiceChecks-v1',status='PASS',tests=rows,automatic_promotions=0,
             service_authority='Candidate standalone exact checkers, not yet public registry or native composition')
    (OUT/'service-validation-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',tests=len(rows))))


if __name__=='__main__':main()
