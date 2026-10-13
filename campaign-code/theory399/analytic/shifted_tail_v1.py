"""Exact h-changing transition and finite vertical totalization checks."""
from pathlib import Path
import json,sympy as s
D=Path(__file__).parent
z=s.symbols('z');T=lambda v:s.Matrix([[0,v**3],[-v**2,0]])
# xi_h=phi^-h(xi). Work on the next row variable z=xi_(h+1),
# with phi(z)=xi_h=z^3 in the polynomial shadow; equality is a
# consequence of actual Witt Frobenius before making this specialization.
transport=T(z).subs(z,z**3);target=T(z**3)
assert transport==target
same_row=transport-T(z);assert same_row!=s.zeros(2)
x=s.Matrix(s.symbols('x:2'));boundary=-3*T(z)*x
assert boundary!=s.zeros(2,1)
rows=[]
for N in [2,3,6,9]:
 # Universal polynomial-tail SDR. Vertical differential is multiplication3.
 # All arrays include the final shifted coordinate, so no top tail is lost.
 d=s.zeros(N+1,N);i=s.zeros(N+1,1);i[0]=1;p=s.ones(1,N+1)
 for j in range(N):d[j,j]=1;d[j+1,j]=-1
 H=s.zeros(N,N+1)
 for j in range(N):
  for k in range(j+1,N+1):H[j,k]=-1
 assert p*d==s.zeros(1,N) and d*H==s.eye(N+1)-i*p and H*d==s.eye(N)
 # Acyclic tail part in horizontal degrees0,1 and vertical degrees-1,0.
 # Tot D: at(-1) tail0; at0 tail1⊕tail0; at1 tail1.
 Dminus=d.col_join(3*s.eye(N));Dzero=(-3*s.eye(N+1)).row_join(d)
 assert Dzero*Dminus==s.zeros(N+1,N)
 wrong=(3*s.eye(N+1)).row_join(d)*Dminus
 assert wrong!=s.zeros(N+1,N)
 # H of the total acyclic tail contraction, same horizontal H,
 # has h0=[H,0], h1=[0;H].
 h0=H.row_join(s.zeros(N,N));h1=s.zeros(N+1,N+1).col_join(H)
 # dH=id-ip: tail cokernel is the retained base in horizontal degree1.
 assert Dminus*h0+h1*Dzero==s.diag(s.eye(N+1)-i*p,s.eye(N))
 rows.append({'tail_length':N,'h_changing_square':True,'total_d_squared_zero':True,'wrong_sign_nonzero':True,'retained_projection_rank_each_vertical_degree':1})
out={'schema':'Theory399ShiftedTailNaturality-v1','tests':[26,27],
 'actual_parameter_input':'Theory392 actual xi_h=phi^(-h)(xi), common denominator3 and original T_h=[[0,xi_h^3],[-xi_h^2,0]].',
 'actual_frobenius':'F_shift(x)_h=phi(x_(h+1)). Since phi(T_(h+1))=T_h, F_shift S=S F_shift and F_shift delta=delta F_shift.',
 'topology':'Coordinatewise Witt Frobenius is continuous for (3,xi)-adic topology and preserves integral lattices. Precomposing with one fixed h-shift preserves every product seminorm and uniform-in-tail c0. Thus F_shift extends entrywise to cone and commutes with i,p,H.',
 'V_attempt':'V_shift(x)_0=0, V_shift(x)_(h+1)=3phi^-1(x_h). FV=3id but VF=3(id-P0), and (delta V-Vdelta)(x)_0=-3T0phi^-1(x0).',
 'V_boundary_defect':[str(t)for t in boundary],'same_row_frobenius_hostile':[[str(v)for v in row]for row in same_row.tolist()],
 'totalization':'Tensor the continuous original SDR with an actual two-term continuous vertical complex K^-1 -> K0 commuting with delta. Finite vertical totalization uses d_h+(-1)^h d_v; i,p,H extend and preserve all total cohomology including negative degree. No arbitrary unbounded/product totalization or tensor-exactness asserted.',
 'nonzero_negative_control':'For K=[Z/9 --3--> Z/9], ker(3)=3Z/9 has order3. In retained horizontal degree0 with delta=0, this gives H^-1=Z/3. This finite coefficient control is not the entire original Ainf complex.',
 'compact_sections':'For an explicitly supplied compact Hausdorff X and continuous E-valued section f, j(f)=(f,0) is continuous into C0 and respects the pointwise delta; p∘j=id. It requires the actual source section and comparison, so no absent geometric source complex is invented.',
 'checks':rows,'remaining':'Original geometric source-to-E section map, actual V/restriction repair at h=0, derived Witt higher forms and solid completed tensor comparison remain pending.',
 'automatic_promotions':0,'native_composition':False}
(D/'shifted-tail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('shifted Frobenius and finite vertical checks',len(rows))
