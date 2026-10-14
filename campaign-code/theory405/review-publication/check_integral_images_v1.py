"""Independent exact integral-image check on admitted matrices, not period replay."""
import json
from pathlib import Path
from hashlib import sha256
from sage.all import ZZ, matrix

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'campaign-code/theory405/root/marking'
def read(name):
    return json.loads((D / name).read_bytes())
def pin(name):
    p = D / name
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=sha256(b).hexdigest())

x = read('original-correspondence-period-bound-v1.json')
y = read('original-second-symmetry-v1.json')
z = read('correspondence-integral-images-v1.json')
M = matrix(ZZ, x['C_original_four_by_sixteen'])
T = matrix(ZZ, y['original16_transcendental_integral_basis']).transpose()
B = matrix(ZZ, z['C_originalK_image_basis'])
Dt = matrix(ZZ, x['C_transpose_image_T_coordinates'])
smith = lambda A: [abs(int(q)) for q in A.smith_form()[0].diagonal() if q]
cols_equal = M.transpose().row_module() == B.transpose().row_module()
rows_equal = M.transpose().row_module() == B.row_module()
out = dict(schema='Theory405IndependentCorrespondenceIntegralImageReview-v1',
    inputs=[pin(n) for n in ['original-correspondence-period-bound-v1.json', 'original-second-symmetry-v1.json', 'correspondence-integral-images-v1.json']],
    C_from_originalK_Smith=smith(M), C_from_primitiveT_Smith=smith(M*T),
    C_transpose_image_in_T_Smith=smith(Dt),
    recorded_basis_interpreted_as_columns_matches=cols_equal,
    recorded_basis_interpreted_as_rows_matches=rows_equal,
    row_basis=[list(map(str, r)) for r in M.transpose().hermite_form().rows() if any(r)],
    automatic_promotions=0, no_full_compact_NS_gluing=True)
out['smith_claims_match'] = all(out[k] == z[k] for k in ['C_from_originalK_Smith', 'C_from_primitiveT_Smith', 'C_transpose_image_in_T_Smith'])
out['status'] = 'PASS-WITH-ROW-COLUMN-QUALIFICATION' if out['smith_claims_match'] and (cols_equal or rows_equal) else 'FAIL'
p = Path(__file__).with_name('integral-images-review-v1.json')
b = (json.dumps(out, indent=2, sort_keys=True)+'\n').encode()
if p.exists() and p.read_bytes() != b:
    raise ValueError('Frozen review differs')
p.write_bytes(b)
print(json.dumps(out, indent=2))
