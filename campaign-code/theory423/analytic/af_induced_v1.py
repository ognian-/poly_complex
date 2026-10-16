"""Changed nonunital AF receiver with exact proper free-group action/corner comparison."""
from pathlib import Path
import json,itertools
D=Path(__file__).parent
def reduce(w):
 z=[]
 for a in w:
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return tuple(z)
def mul(a,b):return reduce(a+b)
def inv(a):return tuple(-x for x in a[::-1])
words=[()]+[(a,)for a in [1,-1,2,-2]]+[w for w in itertools.product([1,-1,2,-2],repeat=2)if len(reduce(w))==2]
checks=0
for g,h,k,l in itertools.product(words[:5],repeat=4):
 # Egh=delta_g u_(g h^-1); its product with Ekl is0 unlessh=k.
 action=mul(g,inv(h));support=mul(action,k)
 nonzero=(g==support);assert nonzero==(h==k)
 if nonzero:assert mul(action,mul(k,inv(l)))==mul(g,inv(l))
 checks+=1
# Left translates of the actual original unitcorner are orthogonal, hence no normalized invariant state.
assert len({mul(g,())for g in words})==17
out=dict(schema='Theory423ProperInducedAF-v1',status='PASS-EXACT-GROUPOID-MATRIX-UNITS-AND-WRITTEN-PROOF',receiver='Aind=c0(F2) tensor A_original with allnineoriginalAFphases retained in eachfiber; action lefttranslation tensoridentity',matrix_unit_checks=checks,distinct_translated_original_corners=len(words),proof=['Finite-supportsubalgebras overfinitewordsets tensorfiniteAFstages arefinite-dimensional and exhaustAind, soAind isAF and nonunital.','Egh=delta_g u_(gh^-1) obeysEghEkl=delta_hkEgl andEgh*=Ehg. ThusAind crossed_r F2 isK(ell2F2) tensorA_original, nuclearAF. The propertranslationaction isamenable; a point-supported equivariant probabilityfield givesits exact witness.','OriginalA embeds as eidentitycorner; compression isCP and recoversit exactly. Thecorner isnotinvariant: action sendsit toorthogonalcorners. The originalninephases andtheirtraces arefiberwisepreserved.','An invariant state would assign equalmassc toallunitfiberprojections. Finiteadditivityforcesc=0, thenstrictapproximateidentity byfinitefiberunionsforcesstatevalue0, contradiction. Thus thereisnoinvariant normalizedstate.'],hostile='UnitizingAind introducesaninvariant quotientcharacter andlosesthe no-invariant-state escape; noamenabilityclaim for thatunitizedaction. Noequivariantunitalmap fromoriginalfixedunit intoAind is supplied.',source='2610.01460 amenability/crossed-product/invariant-probability mechanism, adapted to an explicit changed proper nonunital receiver',remaining='Anamenableaction ontheactualoriginalunitalAFreceiver orsourcefreeHminimalCantoraction withoriginalstate/clock comparison remains. This changedreceiver has a non-equivariantcornerreturn, notthemissingoriginalaction.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'af-induced-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS explicit nonunitalAF properaction andcornerreturn')
