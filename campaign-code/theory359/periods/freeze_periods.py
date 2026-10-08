"""Freeze compact explicit matrices and receipts for root adjudication only."""
import json
from hashlib import sha256
from pathlib import Path
from sage.all import CyclotomicField, ZZ, matrix
import theory359_periods as p
import theory358_periods as inherited

DESTINATION = Path(__file__).resolve().parent

def dump(name, packet):
    path = DESTINATION/name
    path.write_text(json.dumps(packet, indent=2)+'\n')
    return {'path': str(path.relative_to(DESTINATION.parents[2])), 'sha256': sha256(path.read_bytes()).hexdigest(), 'bytes': path.stat().st_size}

labels = p.native.top_labels()
old_cycles = [(I, k) for I in inherited.TRIPLES for k in range(3)]
new_cycles = list(p.family())
old_forms = [(I, 0) for I in inherited.TRIPLES if 0 not in I]+[(I, a) for I in inherited.TRIPLES for a in (1, 2)]
K = CyclotomicField(3); zeta = K.gen()
old_columns = [inherited.top_coordinates(*cycle) for cycle in old_cycles]
new_columns = [p.elliptic_tube_coordinates(*cycle) for cycle in new_cycles]
A = matrix(ZZ, [[c.get(label, 0) for c in old_columns+new_columns] for label in labels])
rows = []
for I, a in old_forms:
    values = [sum(K(c)*(-zeta**2)**i for i,c in enumerate(inherited.normalized_period(I,a,*cycle))) for cycle in old_cycles]
    values += [sum(K(str(c))*zeta**i for i,c in enumerate(p.inherited_torus_form_on_tube(I,a,*cycle))) for cycle in new_cycles]
    rows.append(values)
for pair in p.PAIRS:
    for f in (1,2):
        values = [K(0)]*30+[sum(K(c)*zeta**i for i,c in enumerate(p.period_character(pair,cycle[0],cycle[1],cycle[2],f))) for cycle in new_cycles]
        rows.append(values)
B = matrix(K, rows)
assert A.rank() == B.rank() == 44
assert not B*A.right_kernel_matrix().transpose()
artifacts = []
artifacts.append(dump('marked-family-matrix.json', {
    'schema':'Theory359ActualPeriodNativeFamily-v1', 'shape':[84,120],
    'old_cycles':old_cycles, 'new_cycles':new_cycles,
    'native_labels':labels,
    'columns':[{str(i):int(c.get(label,0)) for i,label in enumerate(labels) if c.get(label,0)} for c in old_columns+new_columns],
    'original_C4_added':0, 'automatic_promotions':0}))
artifacts.append(dump('actual-full-period-matrix.json', {
    'schema':'Theory359ActualAlgebraicPeriodMatrix-v1', 'shape':[44,120],
    'old_forms':old_forms, 'new_forms':[(pair,f) for pair in p.PAIRS for f in (1,2)],
    'old_row_normalization':'divide by(2*pi*i)^3',
    'new_row_normalization':'divide by own eta^(+1 or-1)*Beta(1/3,1/3 or2/3,2/3)*(2*pi*i)^2',
    'coefficient_field':'Q(zeta3), basis1,zeta3; zeta3^2+zeta3+1=0',
    'entries':[{'row':i,'column':j,'coefficients':[str(v) for v in B[i,j].list()]} for i in range(44) for j in range(120) if B[i,j]],
    'rank':44, 'annihilates_all_native_relations':True, 'automatic_promotions':0}))
artifacts.append(dump('exact-family-receipt.json',p.exact_family_receipt()))
artifacts.append(dump('compact-elliptic-receipt.json',p.compact_elliptic_receipt()))
artifacts.append(dump('cm-rational-map-receipt.json',p.cm_rational_map_receipt()))
artifacts.append(dump('native-period-input.json',p.fixture()))
artifacts.append(dump('native-period-result.json',p.receive_packet(p.fixture())))
for relative in ('apoly/theory359_periods.py','tests/test_theory359_periods.py',
                 'campaign-code/theory359/periods/prospective-questions.json',
                 'campaign-code/theory359/periods/actual-elliptic-tubes-proof.md',
                 'campaign-code/theory359/periods/selected-source-reading.json',
                 'campaign-code/theory359/periods/source-correction-impact-audit.json',
                 'campaign-code/theory359/periods/validation-receipt.json',
                 'campaign-code/theory359/periods/numeric-contour-check.py',
                 'campaign-code/theory359/periods/numeric-contour-receipt.json',
                 'campaign-code/theory359/periods/freeze_periods.py'):
    path = DESTINATION.parents[2]/relative
    artifacts.append({'path':relative,'sha256':sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size})
dump('periods-freeze.json',{'schema':'Theory359PeriodAdvisoryFreeze-v1',
    'baseline':'09db66e9bae4a5b85c273765ee0b6c413738e806',
    'blind_packet_sha256':'20ee4b259dad5c279603b877d87ba45e0d4f20744dede3da567dd7e30e5a7b7f',
    'automatic_promotions':0,'artifacts':artifacts,
    'bounded_result':'90 actual elliptic tubes, primitive native40 family, primitive combined44 lattice, actual44 global algebraic forms/period rank; compact primitive versus index3 and fresh source correction retained',
    'remaining':'16 generic and24 additional surface actual producer directions, six overlaps, all84 period question and integral MHS extensions, actual marked CM/KS receiver maps'})
print('Frozen actual native and period matrices; automatic_promotions=0')
