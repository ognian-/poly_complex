"""Ten explicitly supplied native receiver ports; inherited mathematics frozen."""
from autonomous_runtime import declarations
from theory358_services import phase,flow,geometry,forcing,thorin,sparse,cosine,odd,chebyshev,periods,pins

SPECS=(
 ('affine-marked-phase-comparison','Theory358AffinePhaseInput','Theory358AffinePhaseConstruction',phase),
 ('native-sharp-period-flow','Theory358NativeFlowInput','Theory358NativeFlowConstruction',flow),
 ('actual-geometric-cycle-producer','Theory358GeometricReceiverInput','Theory358GeometricReceiverConstruction',geometry),
 ('actual-finite-table-forcing','ActualFiniteTableSide6SmoothForcingInput358','ActualFiniteTableSide6SmoothForcingOutput358',forcing),
 ('actual-thorin-certified-quadrature','Theory358ThorinQuadratureInput','Theory358ThorinQuadratureConstruction',thorin),
 ('actual-all-finite-sparse-ancilla','Theory358SparseAncillaInput','Theory358SparseAncillaConstruction',sparse),
 ('principal-cosine-syntax','Theory358StrictCosinePrimitiveInput','Theory358StrictCosinePrimitiveConstruction',cosine),
 ('global-odd-inverse-syntax','Theory358OddInversePrimitiveInput','Theory358OddInversePrimitiveConstruction',odd),
 ('cosine-gamma-heat-metric','Theory358ChebyshevMetricReceiverInput','Theory358ChebyshevMetricReceiverConstruction',chebyshev),
 ('actual-snc-triple-torus','ActualSNCTripleTorusInput358','ActualSNCTripleTorusConstruction358',periods))
RULES,INTERFACES,RAW_TYPES=declarations(358,SPECS)


def engine(given,*,include_new=True):
    # The inherited root supports the common extension arguments; rebuild once
    # through its preserved policy bridge to retain all357 native declarations.
    from theory357_policy import engine as inherited
    from theory357_interfaces import RULES as old_rules,INTERFACES as old_interfaces,RAW_TYPES as old_types
    from theory357_services import pins as old_pins
    return inherited(given,extra_rules=old_rules+(RULES if include_new else ()),
        extra_interfaces=old_interfaces+(INTERFACES if include_new else ()),
        extra_raw_types=old_types|(RAW_TYPES if include_new else frozenset()),
        extra_pins={**old_pins(),**(pins() if include_new else {})})
