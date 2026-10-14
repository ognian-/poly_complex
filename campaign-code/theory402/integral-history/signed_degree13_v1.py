from sage.all import *
from collections import Counter
from pathlib import Path
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def coefficient_kernel(degree):
 mm,bs=mons(degree),mons(degree-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
def left_multiply_rows(K,degree,u):
 J=matrix.zero(ZZ,5*len(mons(degree-1)),K.nrows())
 for j,row in enumerate(K.rows()):
  for ri in range(5):
   for h,m in enumerate(mons(degree-2)):
    e,sg=pmul(u,m);J[ri*len(mons(degree-1))+mons(degree-1).index(e),j]+=sg*row[ri*len(mons(degree-2))+h]
 return J
A12,K12=coefficient_kernel(12);A13,K13=coefficient_kernel(13);print('coefficient kernels',K12.nrows(),K13.nrows(),flush=True)
U13=block_matrix([[left_multiply_rows(K12,12,u)for u in mons(1)]]);assert A13*U13==0;assert U13.column_module()==K13.row_module();J13=U13.right_kernel_matrix();print('U13',U13.dimensions(),'kernel',J13.nrows(),flush=True)
prev=json.load(gzip.open('campaign-code/theory401/integral-history/signed-degree12-relations-v1.json.gz','rt'));U12=matrix(ZZ,prev['first_ambient_action']);Krel12=matrix(ZZ,prev['new_relation_basis']);V12=matrix(ZZ,prev['second_ambient_action']);Knext12=V12.right_kernel_matrix();assert V12*Knext12.transpose()==0;assert Knext12.nrows()==488;print('explicit next488 basis',flush=True)
# Coordinate left actions are solved once against the saturated K12 basis.
LK=[K12.transpose().solve_right(U12[:,i*(U12.ncols()//3):(i+1)*(U12.ncols()//3)])for i in range(3)]
assert all(x in MatrixSpace(ZZ,x.nrows(),x.ncols())for x in LK);LK=[matrix(ZZ,x)for x in LK]
V13=block_matrix([[block_diagonal_matrix([((-1 if i!=j else 1)*LK[j])for i in range(3)])*Krel12.transpose()for j in range(3)]]);assert U13*V13==0;assert V13.column_module()==J13.row_module();print('V13',V13.dimensions(),'saturated',flush=True)
enc=lambda m:[[int(x)for x in r]for r in m.rows()]
out={'schema':'Theory402IntegralDegree13ResolutionStep-v1','degree12_explicit_next_kernel_rank':Knext12.nrows(),'degree12_explicit_next_kernel_basis':enc(Knext12),'degree13_coefficient_kernel_rank':K13.nrows(),'degree13_relation_rank':J13.nrows(),'degree13_first_map':enc(U13),'degree13_second_map':enc(V13),'degree13_coefficient_matrix':enc(A13),'degree13_relation_basis':enc(J13),'all_integer_column_lattice_equalities':True,'next_kernel_rank':V13.ncols()-J13.nrows(),'side':'LEFT, all unequal-generator crossings contribute minus1','guards':['Bounded through degree13; no untruncated resolution theorem.','Old degree4 torsion remains an input; no graded exterior square-zero substitution.','Full geometric coefficient/cup realization remains independent.'],'automatic_promotions':0};(D/'signed-degree13-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True,default=int)+'\n').encode(),mtime=0));print('DONE',flush=True)
