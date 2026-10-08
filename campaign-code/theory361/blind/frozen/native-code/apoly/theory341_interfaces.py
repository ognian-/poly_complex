"""Actual proof charts, simultaneous diagram descent and heat Gram geometry."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory341_services import overlap, pole, uniform, DEPENDENCY_PATH, DEPENDENCY_SHA
SPECS = (
    ('cover-proof-chart', 'NativeCoverChartInput', 'NativeCoverProofChart', overlap),
    ('full-force-Gram', 'AbelFullForceGramInput', 'NativeAbelFullForceGram', pole),
    ('principal-part-diagram-descent', 'PrincipalPartDiagramInput', 'NativePrincipalPartDiagramDescent', uniform),
)
RULES, INTERFACES, RAW_TYPES = declarations(341, SPECS)
def pins(): return extra_pins(341, DEPENDENCY_PATH, DEPENDENCY_SHA)
def engine(given, *, include_new=True): return extended_engine(341, given, pins, include_new)
