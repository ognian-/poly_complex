"""Independent diagnostic of the explicit four C5 period columns."""
from pathlib import Path
import json
import mpmath as m

m.mp.dps = 70
zeta = m.exp(2j * m.pi / 5)
columns = []
for j in range(4):
    column = [2 * (zeta ** ((j + 1) * a) - zeta ** (j * a))
              * (-1j / 5) * m.beta(m.mpf(a) / 5, m.mpf(1) / 2)
              for a in (1, 2)]
    columns.append([m.re(column[0]), m.im(column[0]),
                    m.re(column[1]), m.im(column[1])])
matrix = m.matrix([[columns[j][i] for j in range(4)] for i in range(4)])
determinant = m.det(matrix)
out = dict(schema="Theory373IndependentC5OrientationDiagnostic-v1",
           authority="numerical diagnostic only; exact sign derivation in review",
           coordinate_order="Re(omega1),Im(omega1),Re(omega2),Im(omega2)",
           complex_orientation_determinant=str(determinant),
           positive_complex_orientation=bool(determinant > 0),
           automatic_promotions=0)
Path(__file__).with_name("C5-orientation-diagnostic-v1.json").write_text(
    json.dumps(out, sort_keys=True, indent=2) + "\n")
print(json.dumps(out))
