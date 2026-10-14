"""Additive literal-specific correction after independent semantic audit."""
from copy import deepcopy
from manual_receiver_families_v1 import FAMILIES as OLD,TESTS as OT
FAMILIES=deepcopy(OLD);TESTS=deepcopy(OT)
# These facets are not applications of the broad old receiver family.
for name,ids in [('fermat-integral-SNC-target',[53]),('full-jet-density-connection-and-object',[109,114,416]),('normal-CP-state-and-core',[369,405,465,466,438]),('AS-Witt-and-prismatic-coefficients',[146,161,188,450])]:
 FAMILIES[name]=[i for i in FAMILIES[name]if i not in ids]
ADD={
'Heisenberg-polynomial-Stokes-to-completed-cellular':([53],[5,16,43,51,58,60]),
'C5-symmetric-powers-Abel-Jacobi-native-adapter':([416],[3,7,43,52,53,66]),
'orientation-local-system-full-nonlinear-overlap':([109],[4,7,52]),
'noncommutative-Nambu-trace-operation':([114],[4,10,45,52]),
'finite-moment-retained-degree7-law-choice':([356,359,369,405],[8,13,34,49,65]),
'native-deck-equivariant-integral-selector-and-retained-average':([438],[1,54,55,56,60,61,72,75]),
'prime-to2-Milnor-Kummer-and-Witt-coefficients':([146,161,188,450],[26,27,42,48,67]),
'F570-marked-Nielsen-Gamma-domains':([465],[34,59,65,74]),
'complete-conditional-Gross-and-Gamma-modified-entropy':([466],[34,35,59,65,74]),
}
for name,(ids,ns)in ADD.items():FAMILIES[name]=ids;TESTS[name]=ns
