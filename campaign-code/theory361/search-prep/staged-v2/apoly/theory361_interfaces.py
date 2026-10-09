"""Eight explicit literal ports; inherited declarations retain their identity."""
from autonomous_runtime import declarations
from theory361_services import (graph, complement, changed_work2, heisenberg,
                               crossed, clock_cells, algebraic_eml, schwartz_stein, pins)

SPECS=(
    ('actual-root-curve-graph-cycle', 'ActualRootCurveGraphCycleInput361', 'ActualRootCurveGraphCycleConstruction361', graph),
    ('actual-full-retained-complement', 'ActualFullRetainedComplementInput361', 'ActualFullRetainedComplementConstruction361', complement),
    ('actual-changed-work2', 'ActualChangedWork2Input361', 'ActualChangedWork2Construction361', changed_work2),
    ('actual-integral-heisenberg', 'ActualIntegralHeisenbergInput361', 'ActualIntegralHeisenbergConstruction361', heisenberg),
    ('actual-three-branch-deck-crossed', 'ActualThreeBranchDeckCrossedInput361', 'ActualThreeBranchDeckCrossedConstruction361', crossed),
    ('actual-original-clock-law-cell', 'ActualOriginalClockLawCellInput361', 'ActualOriginalClockLawCellConstruction361', clock_cells),
    ('actual-algebraic-eml-pair', 'ActualAlgebraicEMLPairInput361', 'ActualAlgebraicEMLPairConstruction361', algebraic_eml),
    ('actual-schwartz-stein-point', 'ActualSchwartzSteinPointInput361', 'ActualSchwartzSteinPointConstruction361', schwartz_stein),
)
RULES, INTERFACES, RAW_TYPES=declarations(361, SPECS)


def engine(given, *, include_new=True):
    import importlib
    from theory357_policy import engine as inherited
    from theory358_services import pins as pins358
    from theory359_services import pins as pins359
    from theory360_services import pins as pins360
    modules=[importlib.import_module('theory'+str(n)+'_interfaces') for n in (357, 358, 359, 360)]
    rules=sum((m.RULES for m in modules), ())+(RULES if include_new else ())
    interfaces=sum((m.INTERFACES for m in modules), ())+(INTERFACES if include_new else ())
    raw=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset())
    source_pins={}
    for supplied in (pins358(), pins359(), pins360(), pins() if include_new else {}):
        for path, expected in supplied.items():
            if path in source_pins and source_pins[path] != expected:
                raise ValueError('conflicting inherited source pin: '+path)
            source_pins[path]=expected
    return inherited(given, extra_rules=rules, extra_interfaces=interfaces,
                     extra_raw_types=raw, extra_pins=source_pins)
