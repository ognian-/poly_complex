"""Exact original PF central masses obstruct a transitive state-preserving phase action."""
from sage.all import *
from pathlib import Path
from collections import defaultdict
import sys,json
D=Path(__file__).parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage
p,g=stage(3);m=defaultdict(lambda:0)
for z in p:m[(z['end'][0][1],z['end'][1][1])]+=z['weight']
assert len(m)==9 and sum(m.values())==1
pairs=[]
for i,(a,x)in enumerate(sorted(m.items())):
 for b,y in sorted(m.items())[i+1:]:
  assert x!=y;pairs.append(dict(phases=[a,b],nonzero_exact_difference=str(x-y)))
out=dict(schema='Theory420AFCentralStateAction-v1',status='PASS',receiver='Actual9factor normal taggedAF closure with retained PFstate, actualstage3central phase projections',central_masses=[dict(phase=k,exact_mass=str(v))for k,v in sorted(m.items())],distinct_pair_checks=pairs,result='Every state-preserving normal starautomorphism fixes all9minimalcentralprojections individually: it permutes them and preserves their pairwise distinct PFmasses. Thus no state-preserving group action on this receiver can be center-ergodic or transitive on phases.',source_boundary='Source2610.01460 constructs a free Hminimal Cantor action leading to a simple crossedproduct. The original PF9factor receiver cannot supply its phase-transitive/minimal adapter under state preservation. An action on each fixed summand can still be amenable; this is not a universal F2amenability obstruction.',changed_receiver_option='A declared changed state could equalize central masses, but that changes the original PFstate. It does not establish isomorphisms of all marked factors or the original graph/recorder overlap maps.',remaining='Construct weaker phasewise F2amenable source action and originalgraph/recorder embedding, or a stated changed-state extension with comparison; alloriginalcup/domain/physicalclock guards remain.',automatic_promotions=0,native_composable=False)
(D/'af-central-action-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS all36PFcentralmass separations; statepreservingcenter fixed')
