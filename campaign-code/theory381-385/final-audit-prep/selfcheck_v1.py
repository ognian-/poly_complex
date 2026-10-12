"""Synthetic auditor guards only; no campaign or mathematical replay."""
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction
import importlib.util
import json

path = Path(__file__).with_name('audit_chain_v1.py')
spec = importlib.util.spec_from_file_location('chain_audit', path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks = []


def rejects(name, operation):
    try:
        operation()
    except (ValueError, OSError):
        checks.append(name)
    else:
        raise AssertionError(name)


with TemporaryDirectory() as directory:
    m.ROOT = Path(directory)
    p = m.ROOT / 'evidence.json'
    p.write_text('{"a":1}\n')
    a = m.Audit()
    ref = a.pin('evidence.json')
    assert a.read(ref) == {'a': 1}
    checks.append('valid evidence pin')
    rejects('path escape', lambda: a.pin('../outside.json'))
    rejects('digest substitution', lambda: a.read({**ref, 'sha256': '0'*64}))
    rejects('byte length substitution', lambda: a.read({**ref, 'bytes': 1}))
    p.write_text('{"a":2}\n')
    rejects('same-length mutation', lambda: a.read(ref))
    p.write_text('{"a":123}\n')
    rejects('end-of-audit stat mutation', a.stable)
assert m.digest({'b': 2, 'a': 1}) == m.digest({'a': 1, 'b': 2})
checks.append('canonical object key order')
assert m.digest([1, 2]) != m.digest([2, 1])
checks.append('literal array order retained')
rejects('quarter effort gate', lambda: m.require(Fraction(1, 5) >= Fraction(1, 4), 'quarter'))
rejects('missing role guard', lambda: m.require({'selected_records', 'reviewed_mathematics'} <= {'selected_records'}, 'roles'))
print(json.dumps(dict(status='PASS', checks=checks, mathematical_replays=0, automatic_promotions=0)))
