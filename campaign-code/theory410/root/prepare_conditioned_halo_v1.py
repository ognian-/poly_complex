"""Root conditioned dispositions after the fresh blind pass and local reviews."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory410/'
def pin(p):
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
data=[
 ('classical-hodge','Both retained target classes have individual prime saturated conic ideals in one K192 complex place. The fixed352-generator cycle catalog maps isomorphically to integral Hodge40, with312 Chow-trivial relations. Twelve actual degree-six elliptic maps contain four independent pullbacks spanning primitive-six H1; the compiler model conversion is explicit. The P quotient has connected kernel and polarization type(2,12). Same-W singular normalization Ext1 and graph-chart overlap are explicit.',
 ['Particular P-marked integral Betti matrices, normalized periods, cups and geometric cochains remain. Family/monodromy comparison relative18/special84/original134, global same-W Ext and reduced obstruction remain.','Catalog Chow equality does not decide arbitrary CH2 or output all principal functions. Original octic24 equations and effective family bounds remain.','CM15 now has four actual independent H1 maps from D30 squared, but its product/Pontryagin switch still vanishes on the12 exceptional supports. CM19 lambda1/2 remains after188 finite-residue exclusions; CM11 has an actual odd-degree isogeny recipe, with full polarization and original detector remaining.'],
 [17,18,19,23,24,29,39,43,47,50,57,68,69,76,77,78,80,81,82,83,86,88,89]),
 ('categorical-kahler','The moment Lagrangian T5 times S2 has a universal holonomy Koszul calculation:32 torsion classes and64 derived trivial-holonomy Betti classes including32 Tor contributions. Fixed nodal theta descends with the retained scalar and order-two boundary line. Same-W local Ext1 and actual overlap supply deformation operands.',
 ['Ambient bubbling, brane/Novikov choices, quilt/Cech and actual categorical response comparison remain.','Fixed nodal descent is not universal theta descent or W. Local double-dual defect length8 is not a global Ext dimension; global obstruction, cusp jets and simultaneous family descent remain.'],
 [15,20,21,22,24,31,32,33,51,80,81,86]),
 ('discrete-lie','The actual Work2 weighted problem crosses a transverse dual release with active constraints5 and111 and a strict quadratic energy improvement. All85 marks,324 constraints and81 sectors are retained. Signed higher Moore repair, Q8 filtered operations and an actual graded residual DGA advance. The full120 action is completely positive on a changed larger algebra.',
 ['General84-parameter fan, optimal integral selectors and geometric marking remain. A larger-algebra CP action does not give inner symmetry of old M81.','Higher relation repairs supported in the complement of the same caps remain obstructed. Original arithmeticity, boundary/building maps, full quotient and exact filtered extension products remain.'],
 [1,4,5,25,28,39,54,58,66,67,73]),
 ('condensed-perfectoid','Intrinsic PD Nygaard precision and a graded conjugate derived comparison are explicit. Additive semilinear inverses are computed on A5 and C11 after unramified extension, with one-dimensional degree-zero kernel/cokernel over F3. The changed CM11 Kummer cover is etale on its stated open set and retains Frobenius orientation.',
 ['Full original integral95/rank10 chains, Tate twists and filtration maps remain. Semilinear additive statements are not Fq-linear equivalences.','Actual AS3 gluing selection, Galois/K_n, singular derived Witt/crystalline comparison and solid tensor/limit arrows remain. The etale open cover does not close the original Bloch/Gysin detector.'],
 [15,22,26,27,31,42,48,51])]
j=dict(schema='Theory410RootConditionedHalo-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,blind_packet=pin(D+'blind/advisory-packet-v1.json'),blind_preceded_conditioning=True,clients=[dict(client_id=c,conditioned_delta=s,residual_after=r,current_consumer_ordinals=n,hard_gate_closed=False,new_native_interfaces=0) for c,s,r,n in data],hard_gates=15,hard_gates_closed=0,authority='Scoped constructions and exact obstructions, no broad benchmark gate closure.',evidence=[pin(D+'root/mathematical-adjudication-v1.md'),pin(D+'review-geometry/advisory-packet-v1.json'),pin(D+'review-breadth/advisory-packet-v1.json')])
p=R/D/'root/conditioned-halo-v1.json'; b=(json.dumps(j,indent=2,sort_keys=True)+'\n').encode()
if p.exists(): assert p.read_bytes()==b
else: p.write_bytes(b)
print('Four conditioned clients;15 broad gates retained')
