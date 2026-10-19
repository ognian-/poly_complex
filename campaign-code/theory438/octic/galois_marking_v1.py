"""Geometrically certified field action and full36 old-marked projection."""
from pathlib import Path
import sys,json,time
from itertools import product
from sage.all import ZZ,QQ,matrix,vector,prod
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
sys.path.insert(0,str(ROOT/'campaign-code/theory436/octic'));sys.path.insert(0,str(ROOT))
import orbit_core_v1 as core
import sympy as sp
from apoly import theory293_hodge as oldmarked
started=time.time();K,L,R,x,F,z,c,s,D,PS=core.setup();ii=z*z
old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
pham=json.loads((HERE/'full-pham-output-v1.json').read_text())
HA=matrix(QQ,old['Aoki']['integral_basis_coefficients']);G=matrix(QQ,old['Aoki']['Gram']);Sat=matrix(QQ,pham['ambient_saturation_basis_in_Aoki_basis']);Gs=matrix(QQ,pham['ambient_saturated_Gram'])
chars=[tuple(a)for a in old['Aoki']['characters']];piv=HA.pivots();Hinv=HA.matrix_from_columns(piv).inverse();Sinv=Sat.inverse()
embeddings=[]
for a in (1,3,5,7):
 for sign in (1,-1):
  cp=sign*c*(1 if a in (1,3)else ii);label=f'{a}:{sign:+d}'
  def sigma(t,a=a,cp=cp):
   return sum(K(L(t)[j])[k]*(z**a)**k*cp**j for j in range(2)for k in range(4))
  assert sigma(c)**2==sigma(z)+sigma(z)**3
  sig8=matrix(QQ,[core.flatten([sigma(c**j*z**k)])for j in range(2)for k in range(4)])
  transformed=matrix.block([[HA.matrix_from_columns(range(8*i,8*i+8))*sig8 for i in range(36)]])
  TA=matrix(ZZ,transformed.matrix_from_columns(piv)*Hinv);assert TA*HA==transformed
  TS=matrix(ZZ,Sat*TA*Sinv);assert TS*Gs*TS.transpose()==Gs
  ratio=cp/c;k=next(k for k in (0,2,4,6)if z**k==ratio);e=(a-1)//2%2
  w=(0,0,(-k//2)%8,e,e,(e-k//2)%8)
  x0,x1,x2,x3,x4,x5=x
  fs=[x2*x2-c*x0*x1,x5*x5-c*x3*x4,x0**4+x1**4-ii*(x3**4+x4**4)]
  conjugates=[R({ex:sigma(co)for ex,co in f.dict().items()})for f in fs]
  phase=R.hom([z**b*q for b,q in zip(w,x)],R)
  assert phase(F)==F
  assert phase(fs[0])==z**(2*w[2])*conjugates[0]
  assert phase(fs[1])==z**(2*w[5])*conjugates[1]
  assert phase(fs[2])==conjugates[2]
  dc=R({ex:sigma(co)for ex,co in D.dict().items()})
  assert dc==z**sum(w)*phase(D)
  embeddings.append(dict(label=label,a=a,sign=sign,cp=cp,sigma=sigma,TA=TA,TS=TS,phase=w))
composition=[]
for ss in embeddings:
 row=[]
 for tt in embeddings:
  zz=ss['sigma'](tt['sigma'](z));cc=ss['sigma'](tt['sigma'](c))
  target=next(q for q in embeddings if q['sigma'](z)==zz and q['cp']==cc)
  assert tt['TA']*ss['TA']==target['TA']
  assert tt['TS']*ss['TS']==target['TS'];row.append(target['label'])
 composition.append(row)
# Arithmetic fixed and norm lattice in the new full ambient integral basis.
I=matrix.identity(ZZ,36);actions=[q['TS']for q in embeddings]
fixed=matrix.block([[T-I for T in actions]]).left_kernel().basis_matrix()
N=sum(actions,matrix(ZZ,36,36))
NC=matrix(ZZ,[fixed.row_module().coordinate_vector(r)for r in N.rows()])
normsmith=[int(q)for q in NC.elementary_divisors()if q]
# Old regular24 comparison, including actual permutation and both orientation signs.
special=oldmarked.special_cycles();C=special['initial_residue_columns'];oldchars=[tuple(a)for a in oldmarked.CHARACTERS]
def evaluate(co):
 p=sp.Poly(sp.expand(co),oldmarked.a,oldmarked.ZETA)
 return sum(QQ(str(q))*c**i*z**j for(i,j),q in p.terms())
M=matrix(L,C.rows,C.cols,[evaluate(q)for q in list(C)])
ANN={tuple(n*a%8 for a in(-1,-1,2,2))for n in(1,3,5,7)}
assert all(tuple(alpha[j]for j in(3,4,2,5))not in ANN for alpha in chars)
perm=(0,3,2,1,4,5);newchars=[tuple(alpha[i]for i in perm)for alpha in chars]
retained=[j for j,alpha in enumerate(newchars)if tuple(alpha[k]for k in(3,4,2,5))in ANN]
assert len(retained)==4 and all(newchars[j]in oldchars for j in retained)
columns=[];marked=[]
for row in HA.rows():
 coeff=core.unflatten(row)*1024
 v=vector(L,24)
 for j in retained:v[oldchars.index(newchars[j])]=-coeff[j]/4
 coordinates=M.solve_right(v)
 assert M*coordinates==v and all(q in QQ for q in coordinates)
 columns.append(v);marked.append(vector(QQ,coordinates))
Mark=matrix(QQ,marked);MarkSat=Sat*Mark
oldGram=matrix(QQ,[[QQ(str(q))for q in row]for row in special['Gram_A_B_C_D'].tolist()])
# An independent socle computation checks the full projected pairing, not only squares.
projected=[]
for row in HA.rows():
 coeff=core.unflatten(row)*1024
 projected.append({newchars[j]:-coeff[j]/4 for j in retained})
GP=matrix(QQ,36,36,lambda i,j:-16*sum(co*projected[j].get(tuple(8-a for a in alpha),0)for alpha,co in projected[i].items())/8**7)
assert Mark*oldGram*Mark.transpose()==GP
# Actual S consistency is a necessary normalization input to the extended map.
E=matrix(QQ,old['relative_saturation']['S_basis_in_Aoki_basis'])
oldS=json.loads((ROOT/'campaign-code/theory436/octic/marked-permutation-output-v1.json').read_text())
assert (E*Mark).row(0)==vector(QQ,oldS['coordinates_in_original_cycle_basis'])
def lattice_image(A):
 d=A.denominator();return matrix(ZZ,d*A).row_module().basis_matrix().change_ring(QQ)/d
image=lattice_image(Mark);imageSat=lattice_image(MarkSat)
rows=lambda A:[[str(q)for q in row]for row in A.rows()]
introws=lambda A:[[int(q)for q in row]for row in A.rows()]
out={'schema':'Theory438Full36ArithmeticMarking-v1','status':'PASS','automatic_promotions':0,'native_ports':0,'arithmetic_action':'conjugation of literal residual surface equations; distinct from coefficient action on normalized character eigenspaces','field_embeddings':[{'label':q['label'],'zeta_image_power':q['a'],'c_image_coefficients':core.coefficient_data([q['cp']])[0],'literal_seed_phase':q['phase'],'Aoki_basis_action':introws(q['TA']),'saturated_basis_action':introws(q['TS'])}for q in embeddings],'composition_order':'table[sigma][tau] = sigma after tau; row-coordinate action T_tau*T_sigma','composition_table':composition,'all_eight_literal_scheme_conjugations_checked':True,'ambient_saturated_arithmetic_fixed_basis':introws(fixed),'fixed_rank':int(fixed.nrows()),'fixed_Gram':introws(fixed*Gs*fixed.transpose()),'full_group_norm':introws(N),'norm_image_smith_in_fixed':normsmith,'norm_index_in_fixed':str(prod(normsmith)),'unpermuted_original_e_projection_rank':0,'permutation':perm,'permutation_determinant':-1,'source_to_old_Omega':-1,'retained_characters_after_permutation':[newchars[j]for j in retained],'retained_source_character_indices':retained,'original24_basis':['A','B','C','D'],'Aoki_to_original_marked':rows(Mark),'ambient_saturation_to_original_marked':rows(MarkSat),'original_marked_image_rank':int(Mark.rank()),'Aoki_marked_image_lattice_basis':rows(image),'saturated_marked_image_lattice_basis':rows(imageSat),'old_marked_Gram':rows(oldGram),'full_projected_Gram_matches_source_socle':True,'first_S_matches_historical_marked_column':True,'remaining':['rational e projector is not an integral projector','integral Chow realization or descent beyond actual norm classes','moving Xi continuation and singular-fibre specialization','native composition'],'authority':'Exact checked source-adapted candidate; root review required.','elapsed_seconds':time.time()-started}
(HERE/'galois-marking-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','field_embeddings':8,'fixed_rank':int(fixed.nrows()),'norm_index':str(prod(normsmith)),'marked_rank':int(Mark.rank()),'Aoki_marked_image':rows(image),'saturated_marked_image':rows(imageSat),'seconds':time.time()-started}),flush=True)
