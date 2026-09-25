"""Current whole-atlas envelope, supplied-object execution and tamper controls."""
from copy import deepcopy
from theory257_adjudication import install,json_data
from theory262_live_search import AtlasObjectBoundSearch

def build():
    e=AtlasObjectBoundSearch();rows=[]
    cases=[
      ('Compile the filtered equation t262-filtered-six.','filtered-spc',['t262-filtered-six']),
      ('Transfer the filtered complex t262-three-term.','filtered-hpl',['t262-three-term']),
      ('Construct the completed Roos contraction of t262-complete-roos.','completed-roos',['t262-complete-roos']),
      ('Find a backward comparison using t262-set-1 into t262-set-2 from t262-set-3.',
       'backward-comparison',['t262-set-1','t262-set-2','t262-set-3']),
      ('Find representing families for the right residual of t262-set-1 into t262-set-2.',
       'residual-families',['t262-set-1','t262-set-2'])]
    try:
        for question,interface,names in cases:
            envelope=e.propose(question)
            goal=e.native.bind(interface,names).to_dict()
            result=e.run(envelope,goal=goal,reviewer='Theory262 main integration',
              evidence='fixed named-input live smoke, not discovery evaluation',checker_budget=3)
            assert result['status']=='constructed',(question,result)
            rows.append({'question':question,'envelope':envelope,'result':result})
        altered=deepcopy(envelope);altered['question']='unrelated'
        try:e.run(altered,goal=goal,reviewer='hostile',evidence='changed question')
        except ValueError:tamper=True
        else:raise AssertionError('changed envelope admitted')
        wrong=e.native.bind('forward-comparison',['t262-set-1','t262-set-2','t262-set-3']).to_dict()
        try:e.run(envelope,goal=wrong,reviewer='hostile',evidence='different requested goal')
        except ValueError:wrong_goal=True
        else:raise AssertionError('wrong goal admitted')
        source=e.propose('Construct the semistable graph-unit collision boundary on the quotient curves.')
        assert source['construction_plan'] is None
        assert not source['generic_record_to_port_binding']
        rows.append({'question':source['question'],'source_only':source})
        counts=dict(e.source.global_index.atlas.connection.execute('select collection,count(*) from records group by collection'))
        install('theory262-live-smoke.json',json_data({'schema':'Theory262LiveSmoke-v1',
          'atlas_counts':counts,'grammar_count':len(e.source.global_index.grammar),
          'coordinate_count':len(e.source.global_index.coordinates),
          'constructed':5,'tamper_rejected':tamper,'different_goal_rejected':wrong_goal,
          'unbound_geometry_stays_source_only':True,'cases':rows,
          'automatic_promotions':0,'authority':'integration smoke, not a heldout discovery or global recall estimate'}))
        print({'constructed':5,'source_only':1,'atlas_counts':counts})
    finally:e.close()

if __name__=='__main__':build()
