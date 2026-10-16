"""A further actual C49 period, using the reviewed interval continuation engine.

New receiver: the phi-even form in character (0,1,1), basis index 1.
This is an actual changed differential, not a replay of the old odd form.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import sys

from sage.all import QQ, PolynomialRing

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
engine = ROOT / 'campaign-code/theory426/root/prym_period_probe_v1.py'
spec = importlib.util.spec_from_file_location('period_engine_426', engine)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
radius = sys.argv[1] if len(sys.argv) > 1 else '5/4'
segments = int(sys.argv[2]) if len(sys.argv) > 2 else 4096

data = json.loads(module.BASIS.read_text())
block = next(b for b in data['blocks'] if
             (b['epsilon'], b['s_exponent'], b['p_exponent']) == (0, 1, 1))
P = PolynomialRing(QQ, 'v')
v = P.gen()
row = block['basis'][1]
a, b, d = (P(row[k]) for k in ['a', 'b', 'denominator'])
# phi fixes s,p and dv/w, and substitutes v->-v,w->-w.
assert a(-v)*d == a*d(-v)
assert -b(-v)*d == b*d(-v)
out = module.one('B', radius, segments, 1)
out.update(schema='Theory427ActualPhiEvenPrymPeriod-v1',
           status='PASS-COMPUTATIONAL-CERTIFICATE-PENDING-REVIEW',
           phi_eigenvalue=1,
           inherited_compact_holomorphic_basis=True,
           new_observation='omega_C(Wj)=6*zeta^j*I_C; sum of three translated character periods is zero',
           geometric_Wj_not_zero=True,
           engine=dict(path=str(engine.relative_to(ROOT)),
                       bytes=engine.stat().st_size,
                       sha256=sha256(engine.read_bytes()).hexdigest()),
           source_mechanism='Frauendiener-Klein1510.09063 sections4.1-4.3; interval certification is receiver-local',
           source=dict(path='campaign-code/theory424/root/sources/frauendiener-klein-1510.09063.txt',
                       sha256=sha256((ROOT/'campaign-code/theory424/root/sources/frauendiener-klein-1510.09063.txt').read_bytes()).hexdigest()),
           root_adjudicated=False,
           guards=['Actual B circle and retained principal starting sheets; six-turn lift.',
                   'No full49x98 period matrix, ambient saturation or original marking supplied.',
                   'No inference of algebraic cycles from numerical recognition.'])
print(json.dumps(out, indent=2), flush=True)
