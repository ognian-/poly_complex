"""Three explicit arithmetic ports; every inherited declaration is retained."""
from autonomous_runtime import declarations
from theory365_services import marked_sampling, graph_metric, variational_arguments, pins

SPECS=(
    ('marked-gem-map-metric-arithmetic', 'MarkedSamplingArithmeticInput365', 'MarkedGEMMapMetricArithmetic365', marked_sampling),
    ('original-graph-local-metric-arithmetic', 'OriginalGraphLocalMetricArithmeticInput365', 'OriginalGraphLocalMetricArithmetic365', graph_metric),
    ('original-clock-variational-arguments-arithmetic', 'OriginalClockVariationalArgumentsInput365', 'OriginalClockVariationalArguments365', variational_arguments),
)
RULES, INTERFACES, RAW_TYPES=declarations(365, SPECS)


def engine(given, *, include_new=True):
    import importlib
    from theory357_policy import engine as inherited
    from theory358_services import pins as pins358
    from theory359_services import pins as pins359
    from theory360_services import pins as pins360
    from theory361_services import pins as pins361
    modules=[importlib.import_module('theory'+str(n)+'_interfaces') for n in (357, 358, 359, 360, 361)]
    rules=sum((m.RULES for m in modules), ())+(RULES if include_new else ())
    interfaces=sum((m.INTERFACES for m in modules), ())+(INTERFACES if include_new else ())
    raw=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset())
    source_pins={}
    for supplied in (pins358(), pins359(), pins360(), pins361(), pins() if include_new else {}):
        for path, expected in supplied.items():
            if path in source_pins and source_pins[path] != expected:
                raise ValueError('conflicting inherited source pin: '+path)
            source_pins[path]=expected
    return inherited(given, extra_rules=rules, extra_interfaces=interfaces,
                     extra_raw_types=raw, extra_pins=source_pins)
