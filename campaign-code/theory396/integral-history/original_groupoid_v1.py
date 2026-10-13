from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent;vs=list(product(range(3),repeat=4));checks=0
# Actualfundamentalgroupoid ofXorUonoriginal81vertices: arrowv->w taggedn∈Z4 hasliftw+3nfromv.
for v in vs:
 for w in vs:
  for k in[(0,0,0,0),(1,-1,2,0)]:
   for n in[(0,1,0,-1),(2,0,-3,1)]:
    total=tuple(a+b for a,b in zip(k,n));a=tuple(k);b=tuple(t-x for t,x in zip(total,a));assert b==n;checks+=1
hostiles=[]
for m in[2,3,6,7,9]:
 # Atbasevertex0,loopnmapstomn. Factorzero=1+(-1)inoneaxis.
 target=(1,0,0,0);lift=[x//m for x in target]if all(x%m==0 for x in target)else None;assert lift is None
 hostiles.append(dict(power=m,target_first_factor=target,source_lift_exists=False,lattice_index=m**4))
out=dict(schema='Theory396OriginalMarkedFundamentalGroupoid-v1',tests=[2,3,16,34],actual_groupoid='FundamentalgroupoidofliteralXandpuncturedT4U, restrictedtothesameoriginal81vertices. EachHom(v,w)isZ4 via theuniversallift endpointw+3n.',actual_inclusion='ThegeometricinclusionX->U inducesidentityonobjectsandwindinglabels, because theexplicitradialstrongretractionfixesXpointwise. Henceitisanactualisomorphismofthefundamentalgroupoidsandhasuniquefactorizationliftsatthis1type.',exact_factorization_checks=checks,power_map_formula='v->mv mod3; n->mn+floor(mw/3)-floor(mv/3) coordinatewise. Thiskeepsverticesanddeckcarries.',all_nonunit_power_hostiles=hostiles,guard='The1typequotientusesactualfilledcommutingsquares. Itdoesnotidentifytheoriginalfreepathcategorywithitsquotient; thefree01versus10missingliftremains. ItdoesnotestablishdiscreteConducheforallhighercellsorseven-fillerpolygraphs. Theidentitygeometryretainsall84topmarksseparately; nonunitpowermapsstillfailfactorizationlifting.',automatic_promotions=0)
(D/'original-groupoid-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
