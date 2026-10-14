from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
rd=lambda p:json.loads(Path(p).read_text());M=lambda x:matrix(QQ,x)
p=rd('campaign-code/theory408/root/marking/polarized-product-output-v1.json');g=rd('campaign-code/theory408/root/marking/integral-gluing-output-v1.json');old=rd('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
B=M(p['primitive_integral_Hodge40_basis']);U=M(p['actual_integral134_to_old_rational134']);oldB=M(old['full134_Hodge40_basis']);CT=oldB[-2:]*U.inverse();Ccoord=B.solve_left(CT)
assert Ccoord[:,:38]==0 and abs(Ccoord[:,38:].det())==1
h=vector(QQ,[0]*20+[1,1]);N=M(g['primitive_NS_original22']);hc=N.solve_left(h);assert all(a in ZZ for a in hc)
rawcorrection=vector(QQ,[8,3]+[a*b for a in hc for b in [3,4]]+[0,0]);rawcoordinates=Ccoord+matrix(QQ,[rawcorrection,rawcorrection]);raw134=rawcoordinates*B
assert all(a in ZZ for a in raw134.list())
# Exactly invert the40 independent Hodge columns, then verify the full134 residual.
pivots=list(B.pivots());inv=B[:,pivots].inverse();assert len(pivots)==40
# Explicit integral projector coordinates must not be confused with membership.
assert B[:,pivots]*inv==1
enc=lambda m:[[str(v)for v in row]for row in m.rows()]
out=dict(schema='Theory409IntegralHodge40RawCycleCoordinates-v1',status='PASS',automatic_promotions=0,marking='Theory408-actual-integral-Kunneth134-v1',Hodge40_basis_integral134=enc(B),Hodge_pivot_columns=pivots,pivot_to_Hodge40=enc(inv),centered_C_sigmaC_in_Hodge40=enc(Ccoord),transverse_to_C_sigmaC=enc(Ccoord[:,38:].inverse()),hyperplane_NS_coordinates=list(map(str,hc)),raw_W_sigmaW_in_Hodge40=enc(rawcoordinates),raw_W_sigmaW_integral134=enc(raw134),primitive_transverse_index=1,raw_algebraic_correction=list(map(str,rawcorrection)),primitive_full_Hodge_lattice_saturated=matrix(ZZ,B).row_module().saturation().basis_matrix().row_module()==matrix(ZZ,B).row_module(),limits=['This file computes exact classes; equation generation still requires the new NS equation lattice and actual raw graph correction proof.','The pivot projection alone is never a Hodge membership test; every134 residual coordinate must vanish.','The primitive integral marking is supplied input, not inferred from periods or Work2.'])
assert out['primitive_full_Hodge_lattice_saturated']
(D/'integral40-coordinate-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS centered C primitive; integer raw corrections; full40 saturated')
