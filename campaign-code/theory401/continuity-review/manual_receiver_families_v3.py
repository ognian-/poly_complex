"""Current literal routing with explicit coefficient, formal and Weil receivers."""
from copy import deepcopy
from manual_receiver_families_v2 import FAMILIES as OLD, TESTS as OT
FAMILIES=deepcopy(OLD); TESTS=deepcopy(OT)
FAMILIES['integral-syzygies-and-higher-relations'].remove(5)
FAMILIES['Work2-full-metric-and-sector'].remove(474)
FAMILIES['sign-character-coefficient-centering']=[5]
TESTS['sign-character-coefficient-centering']=[2,5,16,43,51,58]
FAMILIES['literal-324-period-Lean-adapter']=[474]
TESTS['literal-324-period-Lean-adapter']=[54,55,56,60,61,72]
FAMILIES['actual-CM15-good-prime-Weil-level']=[448,490,529,530]
TESTS['actual-CM15-good-prime-Weil-level']=[17,68]
