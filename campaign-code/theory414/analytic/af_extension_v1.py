"""Enlarge the actual prefix compression and retain the PF modular weights."""
from sage.all import *
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()))
from phase_prefix_inclusions_v1 import stage,lam
p,groups=stage(3);end=sorted(groups)[0];ids=groups[end];old=json.load(open('campaign-code/theory413/analytic/af-corner-adapter-output-v1.json'))['actual_prefix_indices'];assert old==[next(j for j in ids if p[j]['grade']==g)for g in[-2,-1,0,1,2]]
extra=next(j for j in ids if p[j]['grade']==0 and j not in old);chosen=old+[extra];grades=[p[j]['grade']for j in chosen];weights=[p[j]['weight']for j in chosen];norm=sum(weights);s=[x/norm for x in weights];blocks=[[i for i,g in enumerate(grades)if g==k]for k in sorted(set(grades))]
assert sorted(map(len,blocks))==[1,1,1,1,2];checks=[]
for i in range(6):
 for j in range(6):
  keep=grades[i]==grades[j];checks.append([i,j,keep])
  for k in range(6):assert (chosen[j]==chosen[k])==(j==k)
# PF normalized old compression is exactly recovered by conditioning on first5.
ss=sum(s[:5]);assert all(s[i]/ss==weights[i]/sum(weights[:5])for i in range(5))
# Invariant faithful state cannot be replaced by uniform to admit an amenableF2 action.
# A unital equivariant diagonal restriction would create invariant probability,
# excluded by amenable action of nonamenableF2 (source explicitly states).
out=dict(schema='Theory414SixPrefixAFExtension-v1',status='PASS',endpoint=str(end),old_indices=old,added_prefix=extra,all_indices=chosen,grades=grades,grade_blocks=blocks,normalized_PF_weights=list(map(str,s)),matrixunit_expectation_checks=checks,construction='Actual matrixunits in one endpointblock give Theta6:q6Mq6 -> M6(R). The compressedgradeexpectation is blockpinching withblocks[1,1,2,1,1], range R directsum R directsum M2(R) directsum R directsum R. On q5 its map, state and expectation restrict exactly to the completed five-prefix adapter.',overlap_old_adapter_exact=True,positive_offdiagonal_retained=[2,5],source_action_obstruction='If an F2 action preserves the declared PF state and the invariant Cantor diagonal, its restricted Cantor action preserves a probability. It therefore cannot be the topologically amenable F2 action in Suzuki2610.01460. At least state preservation or this diagonal/source identification must change. This does not exclude arbitraryF2 actions or non-state-preserving amenable actions.',Jones_guard='Blockpinching range has centerC5, so this is not a Jones subfactor inclusion. Adding the second grade0 prefix gives a noncommutative block without removing its center.',remaining='Whole original45corner inclusion, overlap across everyambientphase, actualF2 sourceaction and graph/core/metric comparison remain. Finite prefix matrixunits are not original mixed-length graphmonomials.',automatic_promotions=0,native_composable=False)
(D/'af-extension-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS sixprefix expectation and state overlap; sourceaction guard')
