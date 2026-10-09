"""Advisory syntax/schema/independent reconstruction, without backend execution."""
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from types import MappingProxyType

ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(HERE))
import independent_fixtures_v1 as independent
import theory367_ports as ports
from theory267_retrieval import DeterministicTextIndex
from theory316_services import literal
from theory367_source import FamilyPortfolio


def author(name,path):
    spec=importlib.util.spec_from_file_location('_t367_static_'+name,ROOT/path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module


def main():
    for path in HERE.glob('*.py'):compile(path.read_text(),str(path),'exec')
    modules={name:author(name,path) for name,path in (
        ('moment','campaign-code/theory367/orthogonal/moment_poly_constructor_v1.py'),
        ('nygaard','campaign-code/theory367/orthogonal/projective_Nygaard_v1.py'),
        ('clock','campaign-code/theory367/clock-object/exact_ports_v1.py'),
        ('reachability','campaign-code/theory367/higher-history/initialized_reachability_v1.py'))}
    checked=[]
    for path in sorted((HERE/'examples').glob('t367-*-inputs.json')):
        value=json.loads(path.read_text())[0]['value'];literal(value);packet=value['packet']
        if path.name.startswith('t367-moment-'):
            actual=modules['moment'].construct(packet['permutation'],packet['orientation'],packet['root'],packet['parameters'])
        elif path.name.startswith('t367-nygaard-'):
            actual=modules['nygaard'].construct(packet['p'],packet['d'],packet['r'],packet['s'],packet.get('torsion_exponent'))
        elif path.name.startswith('t367-clock-'):
            fn=getattr(modules['clock'],packet['operation'])
            actual=fn(packet['r'],packet['branch'],packet['weight_min'],packet['weight_max']) if packet['operation']=='normal_order_bound' else fn(packet['r'])
        else:
            actual=modules['reachability'].certify(tuple(ports.rational(v) for v in packet['point']),tuple(ports.rational(v) for v in packet['expected_initial']))
        actual=ports.canonical(actual);literal(actual)
        assert ports.exact_equal(actual,value['expected_goal']),path
        checked.append(dict(path=str(path.relative_to(ROOT)),sha256=sha256(path.read_bytes()).hexdigest(),complete_independent_equality=True))
    bad=[True,1,1.0,None,'+1','01','1/00','1/0','1/2/3',' 1','9'*4097,'9'*2468+'/1']
    for value in bad:
        try:ports.rational(value)
        except ValueError:pass
        else:raise AssertionError('raw rational hostile admitted')
    assert not ports.exact_equal(dict(x=True),dict(x=1))
    assert not ports.exact_equal(dict(x=False),dict(x=0))
    # Exercise actual adapter guard code under an explicitly advisory local
    # author injection. This does not activate receive/services/native.
    ports._AUTHORS=MappingProxyType(dict(moment_poly=modules['moment'],nygaard=modules['nygaard'],
                                       clock=modules['clock'],reachability=modules['reachability']))
    local_hostiles=[]
    reach=json.loads((HERE/'examples/t367-reachability-inputs.json').read_text())[0]['value']['packet']
    for name,packet in (
        ('missing-independent-initial',{k:v for k,v in reach.items() if k!='expected_initial'}),
        ('bool-work-budget',dict(reach,budgets=dict(reach['budgets'],work_steps=True))),
        ('enlarged-work-budget',dict(reach,budgets=dict(reach['budgets'],work_steps=257))),
        ('raw-float-point',dict(reach,point=[0.25,*reach['point'][1:]])),
        ('wrong-independent-initial',dict(reach,expected_initial=reach['point'])),
    ):
        try:ports._compute('reachability',packet)
        except ValueError:local_hostiles.append(name)
        else:raise AssertionError('initialized input or resource hostile admitted')
    cone=dict(p=97,d=1,r=24,s=12,source_card_cast=False)
    old_construct=modules['nygaard'].construct
    modules['nygaard'].construct=lambda *args:(_ for _ in ()).throw(AssertionError('pow/constructor called before cap'))
    try:ports._compute('nygaard',cone)
    except ports.FiniteBudgetStop:local_hostiles.append('native cone pre-pow cap')
    else:raise AssertionError('native cone cap failed')
    modules['nygaard'].construct=old_construct
    for operation in ('normal_order_bound','cosine_nonlumpability'):
        packet=json.loads((HERE/'examples'/('t367-clock-high-r-'+operation+'-inputs.json')).read_text())[0]['value']['packet']
        assert ports.exact_equal(ports._compute('clock',packet),independent.clock_result(operation,'1/4','anchored','1','1'))
    try:ports._compute('clock',dict(operation='invariant_ceiling',r='1/4',source_card_cast=False))
    except ValueError:local_hostiles.append('trial variance only')
    else:raise AssertionError('failed trial variance accepted')
    packet=json.loads((HERE/'examples/t367-clock-normal_order_bound-anchored-inputs.json').read_text())[0]['value']['packet']
    for name,extra in (('branch-crosscast',dict(branch='uniform')),('unknown-producer',dict(branch_producer='source_recipe')),
                       ('event-mass-not-floor',dict(selection_scope='Gamma-event-mass')),('zero-global-floor',dict(weight_min='0'))):
        try:ports._compute('clock',dict(packet,**extra))
        except ValueError:local_hostiles.append(name)
        else:raise AssertionError('branch/global-floor hostile admitted')
    ports._AUTHORS=None
    # Explicit aliases use the root registry; similar unrelated IDs remain unique.
    cid='hodge-cubic329-producer-growth'
    rows=[dict(id='t359-question-'+cid,text='hodge cubic producer cycle'),
          dict(id='t360-question-'+cid,text='hodge cubic producer cycle'),
          dict(id='unreviewed-lookalike-'+cid,text='hodge cubic producer cycle'),
          dict(id='zz-distinct',text='hodge cubic producer cycle')]
    index=DeterministicTextIndex(rows);adapter=FamilyPortfolio(index)
    result=adapter.query('hodge cubic producer cycle',4)
    assert len(result['full_scored_metadata'])==4 and len(result['discovery_portfolio'])==3
    assert len(result['display_groups']['registered-question:'+cid])==2
    assert result['discovery_portfolio'][0]['source_record']==rows[0]
    assert {row['source_record']['id'] for row in result['full_scored_metadata']}=={row['id'] for row in rows}
    original=deepcopy(adapter.lookup);adapter.lookup['t359-question-'+cid]['family']='forged'
    try:adapter.verify()
    except ValueError:pass
    else:raise AssertionError('reviewed family mutation admitted')
    adapter.lookup=original
    # The actual author contract remains advisory/unactivated.
    try:ports.verify_author()
    except ValueError as error:unactivated=str(error)
    else:raise AssertionError('advisory author contract executed')
    packet=dict(schema='Theory367RuntimePreparationStaticControls-v2',status='PASS',
        independent_positive_fixtures=checked,raw_rational_hostiles=len(bad),type_sensitive_bool_alias_rejections=2,
        adapter_guard_hostiles=local_hostiles,advisory_author_injection_only=True,
        full_pool_before_cap_and_exact_alias_controls=True,pending_author_contract_rejection=unactivated,
        actual_backend_executed=False,old366_backend_replayed=False,automatic_promotions=0)
    (HERE/'static-controls-v2.json').write_text(json.dumps(packet,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',independent_positive_fixtures=len(checked),raw_rational_hostiles=len(bad),adapter_guard_hostiles=len(local_hostiles),actual_backend_executed=False)))


if __name__=='__main__':main()
