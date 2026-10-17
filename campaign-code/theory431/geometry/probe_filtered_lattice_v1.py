from sage.all import *
from pathlib import Path
import json,time,ast
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory430/geometry/probe_changed_filtration_v1.py');nodes=[]
for n in ast.parse(src.read_text()).body:
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='rows'for t in n.targets):break
 if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='D'for t in n.targets):continue
 nodes.append(n)
ns={'__file__':str(src)};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),ns)
Q,K,N,Fs,Vs,Ft,cc=[ns[k]for k in ['Q','K','N','Fs','Vs','Ft','cc']];rows=[]
for tag,X in [('changed_unipotent',identity_matrix(Q,6)),('changed_diagonal',diagonal_matrix(Q,[2,4,5,7,8,10]))]:
 if tag=='changed_unipotent':X[0,4]=1;X[2,5]=2
 Y=zero_matrix(K,6);ff=identity_matrix(Q,6);vv=identity_matrix(Q,6)
 for i in range(N):Y+=3**(N-1-i)*(ff*X*vv).change_ring(K)*cc[i];ff=ff*Ft;vv=vv*Vs
 det=Y.det();assert det and det.valuation()<det.precision_absolute();Yi=Y.inverse();J=block_matrix(K,[[zero_matrix(K,3),identity_matrix(K,3)],[-identity_matrix(K,3),zero_matrix(K,3)]]);Jt=Yi.T*J*Yi
 # This pairing is transported from the stated source coordinate alternating form; it is not silently the source geometric polarization.
 assert all(x==0 for x in (Y.T*Jt*Y-J).list());minv=min(x.valuation()for x in Jt.list()if x);assert minv<0
 # elementary divisors by exact valuation Gaussian pivoting in the DVR; precision gaps checked at each chosen pivot.
 A=matrix(Y);vals=[]
 for k in range(6):
  candidates=[(A[i,j].valuation(),i,j)for i in range(k,6)for j in range(k,6)if A[i,j]and A[i,j].valuation()<A[i,j].precision_absolute()];v,i,j=min(candidates);A.swap_rows(k,i);A.swap_columns(k,j);pivot=A[k,k];vals.append(int(v))
  for i in range(k+1,6):
   f=A[i,k]/pivot
   for j in range(k+1,6):A[i,j]-=f*A[k,j]
   A[i,k]=0
 assert sum(vals)==det.valuation()
 rows.append(dict(candidate=tag,determinant_valuation=int(det.valuation()),lattice_elementary_divisor_valuations=vals,transported_pairing_minimum_valuation=int(minv),transported_pairing_not_integral_on_standard_target_lattice=True,transported_pairing_integral_unimodular_on_Y_source_lattice=True,old_target_lattice_identification=False,exact_F_compatibility='Inherited scalar-return telescope for the exact averages; finite entries only certify invertibility.',transport='Lambda_new=Y Lambda_source, Fil_new=Y Fil_source, pairing_new=(Y^-1)^T pairing_source Y^-1',geometric_polarization_guard='The printed J is a coordinate symplectic test form. If the actual source integral filtered polarization is supplied, transport it by the same formula; this calculation does not identify J with that geometric form.'))
out=dict(schema='Theory431ChangedFilteredLatticeTransport-v1',status='PASS',rows=rows,remaining='Identify the transported lattice and actual polarization with an integral geometric J7 lift, with divided Frobenius and finite PD comparison. Formal transport does not construct that lift.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'filtered-lattice-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS filteredlattice',time.time()-start)
