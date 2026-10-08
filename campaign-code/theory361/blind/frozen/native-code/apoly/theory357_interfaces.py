"""Explicit new literal ports added to the preserved inherited native registry."""
from autonomous_runtime import declarations
from theory357_policy import engine as inherited_engine
import theory357_gamma as gamma_module
import theory357_diffuse as diffuse_module
import theory357_cases as cases_module
import theory357_computation as computation_module
from theory357_services import gamma,diffuse,cases,computation,pins

SPECS=(
    ('gamma-tilted-observer-and-finite-ancilla',gamma_module.INPUT_SORT,gamma_module.OUTPUT_SORT,gamma),
    ('actual-diffuse-commutator-gamma',diffuse_module.INPUT_SORT,diffuse_module.OUTPUT_SORT,diffuse),
    ('named-cross-lineage-construction',cases_module.INPUT_SORT,cases_module.OUTPUT_SORT,cases),
    ('eml-recorder-and-smooth-routing',computation_module.INPUT_SORT,computation_module.OUTPUT_SORT,computation))
RULES,INTERFACES,RAW_TYPES=declarations(357,SPECS)

def engine(given,*,include_new=True):
    return inherited_engine(given,extra_rules=RULES if include_new else (),
        extra_interfaces=INTERFACES if include_new else (),
        extra_raw_types=RAW_TYPES if include_new else (),extra_pins=pins() if include_new else {})
