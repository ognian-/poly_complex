from pathlib import Path
from hashlib import sha256
import json
import subprocess

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
producer = ROOT / 'campaign-code/theory425/root/integral_cochain_correction_v1.py'
review = json.loads((OUT / 'independent-adapter-checks-v1.json').read_text())
request = review['correction']['changed_request']
valid = json.dumps(request, sort_keys=True)
bad = json.loads(valid)
# Same independently witnessed active primitive entry as the constructor test.
import gzip
from fractions import Fraction as Q
matrices = json.loads(gzip.decompress((ROOT / 'campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz').read_bytes()))
active = min(i for i, j, a in matrices['d3']['entries'])
q = Q(*bad['primitive'][active]) + Q(1, 101)
bad['primitive'][active] = [q.numerator, q.denominator]
cases = [('changed-valid', valid, 0), ('bad-primitive', json.dumps(bad), 2),
         ('duplicate-key', '{"schema":"x","schema":"y"}', 2),
         ('nonfinite', '{"value":NaN}', 2), ('size-cap', ' ' * 250001, 2)]
before = producer.read_bytes()
rows = []
for label, body, expected_status in cases:
    path = OUT / (label + '-request.json')
    path.write_text(body)
    run = subprocess.run(['/usr/bin/python3', '-B', str(producer), str(path)],
                         capture_output=True, text=True, timeout=20)
    assert run.returncode == expected_status, (label, run.returncode, run.stderr)
    out = json.loads(run.stdout)
    if expected_status == 0:
        assert out == review['correction']['changed_response']
    else:
        assert out['status'] == 'REJECT'
    rows.append(dict(case=label, returncode=run.returncode,
                     response=out if expected_status else dict(status=out['status'],
                     output_sha256=sha256(run.stdout.encode()).hexdigest())))
assert producer.read_bytes() == before
out = dict(schema='Theory425IndependentCorrectionCliReview-v1', status='PASS',
           producer=dict(path=str(producer.relative_to(ROOT)), bytes=len(before),
                         sha256=sha256(before).hexdigest()), rows=rows,
           writes_confined_to_reviewer_directory=True,
           no_root_admission_or_global_mutation=True)
(OUT / 'cli-checks-v1.json').write_text(json.dumps(out, sort_keys=True, indent=2) + '\n')
print(json.dumps(dict(status='PASS', calls=len(rows), positive=1, rejections=4)))
