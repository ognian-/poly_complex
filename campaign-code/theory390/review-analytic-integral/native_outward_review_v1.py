"""Codomain-disjointness proof check and exact endpoint serialization audit."""
from pathlib import Path
from fractions import Fraction
import json, runpy, itertools
ROOT=Path(__file__).resolve().parents[3]; D=Path(__file__).parent
S=runpy.run_path(str(ROOT/'campaign-code/theory390/integral-history/native_tag_service_v1.py'))
controls=['S:'+q for q in S['STATES']]+['F:'+q for q in S['STATES']]+['L:'+q for q in S['STATES']]+['A:'+q for q in S['RECORDS']]+['R:'+q for q in S['RECORDS']]
incoming={}; inverse={}; count=0
for control,symbol in itertools.product(controls,S['SYMBOLS']):
    try:_,dest,written,move=S['transition'](control,symbol)
    except ValueError:continue
    assert dest not in incoming or incoming[dest]==move
    incoming[dest]=move
    key=dest,written; assert key not in inverse
    inverse[key]=control,symbol; count+=1
# A new word, rather than the four saved traces. Inverse consumes only post-state.
word='101010'; result=S['execute']({'schema':'Theory390TagRecorderInput-v1','word':word}); empty=S['EMPTY']; initial={i:(c,'E',0)for i,c in enumerate(word)}; initial[len(word)+2]=('_','P',0)
tape=dict(initial); head=0; control='S:read'; states=[]
canonical=lambda x:{k:v for k,v in x.items()if v!=empty}
for step in result['native_trace']:
    states.append((canonical(tape),head,control)); tape[head]=tuple(step['written']); head=step['position']; control=step['control']
for expected in reversed(states):
    oldhead=head-incoming[control]; oldcontrol,oldsymbol=inverse[control,tape.get(oldhead,empty)]; tape[oldhead]=oldsymbol; head=oldhead; control=oldcontrol
    assert (canonical(tape),head,control)==expected
assert canonical(tape)==initial
out={'native':{'all_allowed_local_transitions':count,'each_destination_control_has_fixed_incoming_displacement':True,'destination_control_written_symbol_pairs_disjoint':True,'changed_word':word,'changed_native_steps_reversed':len(states),'inverse_uses_saved_old_symbols':False,'only_allowed_partial_domain_injectivity':True}}
audits=[]
for name in ['thorin-output-v1.json','thorin-changed-output-v1.json','thorin-stein-output-v1.json','physical-output-v1.json','physical-changed-output-v1.json']:
    data=json.loads((ROOT/'campaign-code/theory390/analytic'/name).read_text()); n=0
    def scan(v):
        global n
        if isinstance(v,list) and len(v)==2 and all(type(x)is str for x in v):
            try:a,b=map(Fraction,v)
            except ValueError:return
            assert a<=b
            # These files use dyadic interval endpoints; other string pairs are absent.
            assert all(x.denominator&(x.denominator-1)==0 for x in [a,b]); n+=1
        elif isinstance(v,list):
            for x in v:scan(x)
        elif isinstance(v,dict):
            for x in v.values():scan(x)
    scan(data);audits.append({'file':name,'ordered_dyadic_interval_pairs':n})
out['outward_serialization']=audits
out['automatic_promotions']=0
(D/'native-outward-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
