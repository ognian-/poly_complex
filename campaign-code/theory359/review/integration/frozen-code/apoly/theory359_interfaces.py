"""Ten actual literal receiver ports; no standing-gate output cast."""
from autonomous_runtime import declarations
from theory359_services import star,higher,full_metric,local_moment,gamma_trace,elliptic,hermitian,milnor,cube_prior,galois_norm,pins
SPECS=(
 ('actual-aligned-star-flow','ActualAlignedStarFlowInput359','ActualAlignedStarFlowConstruction359',star),
 ('actual-chosen-work2-higher','ActualChosenWork2HigherInput359','ActualChosenWork2HigherConstruction359',higher),
 ('actual-snc-full-log-metric','ActualSNCFullLogMetricInput359','ActualSNCFullLogMetricConstruction359',full_metric),
 ('actual-snc-local-moment','ActualSNCLocalMomentInput359','ActualSNCLocalMomentConstruction359',local_moment),
 ('actual-snc-original-gamma-trace','ActualSNCGammaTraceInput359','ActualSNCGammaTraceConstruction359',gamma_trace),
 ('actual-snc-elliptic-tube','ActualSNCEllipticTubeInput359','ActualSNCEllipticTubeConstruction359',elliptic),
 ('actual-hermitian-fourfold-lattice','ActualHermitianFourfoldInput359','ActualHermitianFourfoldConstruction359',hermitian),
 ('actual-inseparable-milnor-product','ActualInseparableMilnorInput359','ActualInseparableMilnorConstruction359',milnor),
 ('actual-upper-sphere-cube-prior','ActualUpperSphereCubePriorInput359','ActualUpperSphereCubePriorConstruction359',cube_prior),
 ('actual-hermitian-galois-norm','ActualHermitianGaloisNormInput359','ActualHermitianGaloisNormConstruction359',galois_norm))
RULES,INTERFACES,RAW_TYPES=declarations(359,SPECS)

def engine(given,*,include_new=True):
    from theory357_policy import engine as inherited
    from theory357_interfaces import RULES as r357,INTERFACES as i357,RAW_TYPES as t357
    from theory358_interfaces import RULES as r358,INTERFACES as i358,RAW_TYPES as t358
    from theory358_services import pins as p358
    return inherited(given,extra_rules=r357+r358+(RULES if include_new else ()),extra_interfaces=i357+i358+(INTERFACES if include_new else ()),extra_raw_types=t357|t358|(RAW_TYPES if include_new else frozenset()),extra_pins={**p358(),**(pins()if include_new else {})})
