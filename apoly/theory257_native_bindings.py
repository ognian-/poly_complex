"""Execute three reviewed source-data bindings, not generic grammar coercions."""
from fractions import Fraction
import json
from copy import deepcopy
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory257_search import CampaignSearch
from theory257_math_kernels import cyclic_lift, quotient_table, hall_slacks


def rational(value):
    if not isinstance(value,dict) or set(value)!={'numerator','denominator'}:
        raise ValueError('exact source rational required')
    if any(type(value[k]) is not int for k in value) or value['denominator']<=0:
        raise ValueError('invalid rational fields')
    return Fraction(value['numerator'],value['denominator'])


def check_bound(obj):
    """Native receiver adapter: named data sorts have distinct decoders."""
    data=obj['data'];sort=obj['sort']
    if sort=='CyclicAffineLiftData':
        result=cyclic_lift(data['modulus'],data['c'],data['rhs'])
        if result['lifts']!=data['solutions']: raise ValueError('source lift list is wrong')
        return result
    if sort=='FiniteQuotientWitnessData':
        p=data['prime'];h=data['subgroup']
        if type(p) is not int or p!=7 or h!=[1,6]:
            raise ValueError('receiver scoped to the pinned F7 sign fixture')
        q=[min(x,(-x)%p) for x in range(p)]
        result=quotient_table(q,[[(i+j)%p for j in range(p)] for i in range(p)])
        return {'outputs_11':sorted(result['outputs'][1,1]),'functional_descent':result['descends'],
                'witness_count':result['witness_count']}
    if sort=='RationalTransportWitnessData':
        slacks=hall_slacks(list(map(rational,data['left_marginal'])),
                          list(map(rational,data['right_marginal'])),data['support'])
        return {'slacks':slacks,'nonnegative_transport_exists':all(Fraction(x['slack'])>=0 for x in slacks)}
    raise ValueError('no reviewed decoder for this sort')


def run(*,calibration_only=False,version='v2'):
    engine=CampaignSearch(calibration_only=calibration_only)
    try:
        state={'id':'T257-native-seeds','question':'Check exact admitted source data',
               'objects':{},'relations':[],'guards':{},'events':[],'branches':[],
               'budgets':{'exact_checker_calls':3},'source_versions':engine.pins()}
        results=[]
        for binding in engine.interfaces.bindings.values():
            oid=binding['id']+':data'
            state=engine.interfaces.bind_seed(state,binding['id'],oid)
            obj=state['objects'][oid]
            result=check_bound(obj)
            hostile=deepcopy(obj);hostile['sort']='TypedPacket'
            try: check_bound(hostile)
            except ValueError: hostile_rejected=True
            else: hostile_rejected=False
            assert hostile_rejected
            results.append({'binding_id':binding['id'],'record_id':binding['record_id'],
              'native_decoder':obj['sort'],'result':result,'generic_sort_rejected':hostile_rejected,
              'authority':'exact source-data admission followed by named finite receiver check'})
        assert results[0]['result']['lifts']==[]
        assert results[1]['result']['outputs_11']==[0,2]
        assert not results[2]['result']['nonnegative_transport_exists']
        packet={'schema':'Theory257NativeBindings-'+version,'state':state,'checks':results,
          'reviewed_registry_count':len(engine.interfaces.records),
          'reviewed_registry_digest':engine.interfaces.registry_digest,
          'code_sha256':file_sha(__file__),'verified_source_data_bindings':3,
          'generic_grammar_port_bindings':0,'P19943_to_P19947_bound':False,
          'automatic_promotions':0}
        install('adjudication/theory257/native-bindings-'+version+'.json',json_data(packet))
        print({'source_data_bindings':3,'native_finite_checks':3,'generic_bindings':0})
    finally: engine.close()


if __name__=='__main__':run()
