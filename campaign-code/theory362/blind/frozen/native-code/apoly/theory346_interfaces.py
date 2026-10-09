"""Literal metric clients, with the mandatory inherited forcing-chart guard."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory346_metric as metric_module
import theory346_lie as lie_module
import theory346_combinatorial as combinatorial_module
import theory346_singular as singular_module
from theory346_services import metric,lie,combinatorial,singular,DEPENDENCY_PATH,DEPENDENCY_SHA

SPECS=(
    ('finite-cochain-metric-transport',metric_module.INPUT_SORT,metric_module.OUTPUT_SORT,metric),
    ('compact-lie-metric-flux',lie_module.INPUT_SORT,lie_module.OUTPUT_SORT,lie),
    ('oriented-hyperideal-cell-metric',combinatorial_module.INPUT_SORT,combinatorial_module.OUTPUT_SORT,combinatorial),
    ('singular-capacity-spectral-comparison',singular_module.INPUT_SORT,singular_module.OUTPUT_SORT,singular),
)
RULES,INTERFACES,RAW_TYPES=declarations(346,SPECS)


def pins():return extra_pins(346,DEPENDENCY_PATH,DEPENDENCY_SHA)


def engine(given,*,include_new=True):
    return install_inherited_forcing_guard(extended_engine(346,given,pins,include_new))
