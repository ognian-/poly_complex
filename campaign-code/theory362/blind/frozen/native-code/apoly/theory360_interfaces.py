"""Six literal construction ports; no standing target receives an output cast."""
from autonomous_runtime import declarations
from theory360_services import two_star,d8_filtration,d8_cover,triple_period,mellin,complex_support,pins
SPECS=(
 ('actual-balanced-two-star','ActualTwoStarInput360','ActualTwoStarConstruction360',two_star),
 ('actual-d8-integral-filtration','ActualD8FiltrationInput360','ActualD8FiltrationConstruction360',d8_filtration),
 ('actual-work2-d8-cover','ActualWork2D8CoverInput360','ActualWork2D8CoverConstruction360',d8_cover),
 ('actual-triple-pochhammer','ActualTriplePochhammerInput360','ActualTriplePochhammerConstruction360',triple_period),
 ('actual-original-clock-mellin','ActualOriginalClockMellinInput360','ActualOriginalClockMellinConstruction360',mellin),
 ('actual-complex-deck-support','ActualComplexDeckSupportInput360','ActualComplexDeckSupportConstruction360',complex_support))
RULES,INTERFACES,RAW_TYPES=declarations(360,SPECS)
def engine(given,*,include_new=True):
 from theory359_interfaces import engine as inherited
 from theory359_interfaces import RULES as r359,INTERFACES as i359,RAW_TYPES as t359
 from theory359_services import pins as p359
 from theory357_policy import engine as old
 from theory357_interfaces import RULES as r357,INTERFACES as i357,RAW_TYPES as t357
 from theory358_interfaces import RULES as r358,INTERFACES as i358,RAW_TYPES as t358
 from theory358_services import pins as p358
 return old(given,extra_rules=r357+r358+r359+(RULES if include_new else ()),extra_interfaces=i357+i358+i359+(INTERFACES if include_new else ()),extra_raw_types=t357|t358|t359|(RAW_TYPES if include_new else frozenset()),extra_pins={**p358(),**p359(),**(pins()if include_new else {})})
