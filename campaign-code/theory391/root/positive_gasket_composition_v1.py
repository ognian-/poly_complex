"""Exact changed positive gasket selectors and their composition coherence."""
from pathlib import Path
import json,sys
from sage.all import QQ,matrix
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory390/root'))
sys.path.insert(0,str(R/'campaign-code/theory389/root'))
from run_positive_experiments_v1 import gasket_input
from positive_chain_service_v1 import execute
from chain_composition_service_v1 import execute as unconstrained
OUT=Path(__file__).with_name('experiments')
def enc(A):return [[str(x) for x in row] for row in A.rows()]
def put(n,x):(OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def run(name,z):
    put(name+'-input-v1.json',z);r=execute(z);put(name+'-output-v1.json',r)
    assert r['status']=='checked',r
    p=matrix(QQ,z['projection']);S=matrix(QQ,r['optimal_section'])
    rows=[i for i,d in enumerate(z['degrees']) if d==0]
    cols=[i for i,d in enumerate(z['small_degrees']) if d==0]
    forced=[]
    for i in rows:
        for j in cols:
            if p[j,i]!=1:
                assert S[i,j]==0;forced.append([i,j])
    print(name,r['tangent_dimension'],len(forced),r['optimal_energy'],flush=True)
    return S,dict(name=name,forced_zero_entries=forced,active_indices=r['active_indices'],energy=r['optimal_energy'],positivity_penalty=r['positivity_energy_penalty'])
def main():
    # a:C1->C0 and b:C2->C1 are actual successive gasket retractions.
    a=gasket_input(0,'last','-2/3');b=gasket_input(1,'last','-2/3')
    assert a['boundary']==b['small_boundary']
    pa,pb=matrix(QQ,a['projection']),matrix(QQ,b['projection'])
    Ta,Tb=matrix(QQ,a['feasible_section']),matrix(QQ,b['feasible_section'])
    deg0=a['small_degrees'];nc=len(deg0)
    pc=matrix(QQ,1,nc,[int(d==0) for d in deg0]);Tc=matrix(QQ,nc,1);Tc[0,0]=1
    Gc=matrix.identity(QQ,nc);Uc=matrix(Gc);Uc[0,1]=QQ(4)/5;Gc=Uc.transpose()*Uc
    c=dict(schema='PositiveChainSectionInput-v1',degrees=deg0,small_degrees=[0],boundary=a['small_boundary'],small_boundary=[['0']],metric=enc(Gc),projection=enc(pc),feasible_section=enc(Tc))
    ba=dict(b,small_degrees=a['small_degrees'],small_boundary=a['small_boundary'],projection=enc(pa*pb),feasible_section=enc(Tb*Ta))
    ac=dict(a,small_degrees=[0],small_boundary=[['0']],projection=enc(pc*pa),feasible_section=enc(Ta*Tc))
    bac=dict(b,small_degrees=[0],small_boundary=[['0']],projection=enc(pc*pa*pb),feasible_section=enc(Tb*Ta*Tc))
    Sa,ra=run('positive-a',a);Sb,rb=run('positive-b',b);Sc,rc=run('positive-c',c)
    Sba,rba=run('positive-ba',ba);Sac,rac=run('positive-ac',ac);Sbac,rbac=run('positive-bac',bac)
    Kba=Sb*Sa-Sba;Kac=Sa*Sc-Sac
    Kba_c=Sba*Sc-Sbac;Kb_ac=Sb*Sac-Sbac
    assert Kba*Sc+Kba_c==Sb*Kac+Kb_ac
    assert Kba!=0 or Kac!=0
    def direct_defect(z,S,T):
        raw=unconstrained(dict(z,schema='ChainCompositionCorrectionInput-v1'))
        Qi=matrix(QQ,raw['quotient_metric']).inverse();G=matrix(QQ,z['metric'])
        E=lambda V:(Qi*V.transpose()*G*V).trace()
        val=E(T)-E(S);assert val>=0
        return str(val)
    result=dict(schema='Theory391PositiveComposition-v1',automatic_promotions=0,receiver='Actual Theory180 gasket C2->C1->C0->point, retained last-owner projections and declared changed positive metrics',
        cases=[ra,rb,rc,rba,rac,rbac],nonzero_composition_defect_ranks=[int(Kba.rank()),int(Kac.rank())],
        ba_energy_defect=direct_defect(ba,Sba,Sb*Sa),ac_energy_defect=direct_defect(ac,Sac,Sa*Sc),
        three_step_energy_defect=direct_defect(bac,Sbac,Sb*Sa*Sc),
        exact_associator_identity=True,identity='K_ba S_c + K_(ba)c = S_b K_ac + K_b(ac)',
        coefficient_guard='Unique positive minimizers are rational; no integral selector or erased graph-cycle claim.',
        metric_guard='Each source uses its displayed metric; intermediate metrics are not asserted to be quotient-induced from the finest metric.',
        primitive_chain_corrections={'K_ba':enc(Kba),'K_ac':enc(Kac),'K_(ba)c':enc(Kba_c),'K_b(ac)':enc(Kb_ac)})
    put('positive-composition-v1.json',result);print(json.dumps({k:result[k] for k in ['nonzero_composition_defect_ranks','ba_energy_defect','ac_energy_defect','three_step_energy_defect','exact_associator_identity']}))
if __name__=='__main__':main()
