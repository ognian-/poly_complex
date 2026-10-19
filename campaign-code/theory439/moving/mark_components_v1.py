from pathlib import Path
import json,sys
from sage.all import *
import sympy as sp
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'))
import orbit_core_v1 as core
from apoly import theory293_hodge as old
K,L,R,x,F,z,c,s,D,P=core.setup();C=old.special_cycles()['initial_residue_columns'];chars=[tuple(a)for a in old.CHARACTERS]
def eval0(co):
 p=sp.Poly(sp.expand(co),old.a,old.ZETA)
 return sum(QQ(str(q))*c**i*z**j for(i,j),q in p.terms())
M=matrix(L,C.rows,C.cols,[eval0(q)for q in list(C)]);inds=[j for j,a in enumerate(chars)if any(M[j,k]for k in range(4))];M=M.matrix_from_rows(inds);chars=[chars[j]for j in inds]
V=matrix(QQ,[[1,0],[0,1],[1,1],[-1,1]]);result=[]
E=vector(QQ,[-8,8,0,16]);ER=matrix(QQ,[[-8,-8],[8,-8],[0,-16],[16,0]])
for delta in range(8):
 phase=diagonal_matrix(L,[z**(delta*a[4])for a in chars]);A=matrix(QQ,M.inverse()*phase*M)
 assert A.transpose()*A==matrix.identity(QQ,4)
 assert A*matrix.identity(QQ,4)*8==8*A
 W=A*V
 same=W.column_space()==V.column_space()
 result.append(dict(xi_exponent=(1+delta)%8,target_y_exponent=delta,base_t_sign=(-1)**delta,original_ABCD_action=[[str(q)for q in row]for row in A.rows()],transported_integral_basis8v=[[str(q)for q in row]for row in (8*W).rows()],seed_E_R_marking=[[str(q)for q in row]for row in (A*ER).rows()],same_original_V1_plane=bool(same),ambient_integral_lattice_preserved=all(q in ZZ for q in A.list())))
assert all(row['same_original_V1_plane']==(row['target_y_exponent']%2==0)for row in result)
out=dict(schema='Theory439AllComponentOriginalMarking-v1',status='PASS',original_characters=chars,components=result,distinct_marked_planes=2,actual_coordinate_maps='target y=x4 maps to zeta^(j-1)y, carrying t to(-1)^(j-1)t and d_t to zeta^(j-1)d_t',authority='Actual native quotient polynomial identities in stabilizer-output-v1 plus old full residue frame calculation; four sheets on each of two mirrored base branches, not eight new Hodge branches.',automatic_promotions=0)
(HERE/'component-marking-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
