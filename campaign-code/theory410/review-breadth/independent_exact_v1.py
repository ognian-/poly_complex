from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,hashlib
D=Path('campaign-code/theory410/review-breadth'); out={}
def read(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def enc(M):return [[str(z) for z in r] for r in M.rows()]
# Reconstruct actual ribbon pairing from original cycle columns, without using saved410 form.
p0=read('campaign-code/theory409/analytic/period-transport-output-v1.json');C=matrix(QQ,p0['cycle_columns']);T=matrix(ZZ,p0['deck_matrix']);I=matrix.zero(QQ,20)
for v in range(5):
 hh=[(6*v+k,1) if side==0 else (6*(v-1)+k,-1) for k in range(6) for side in range(2) if (side==0 and v<4)or(side==1 and v>0)]
 for a in range(len(hh)):
  e,se=hh[a]
  for b in range(a+1,len(hh)):
   f,sf=hh[b];u=C.row(e);w=C.row(f);I+=se*sf*(u.column()*w.row()-w.column()*u.row())/2
I=I.change_ring(ZZ);assert I==matrix(ZZ,read('campaign-code/theory410/analytic/curve-ribbon-output-v1.json')['intersection_matrix']);assert I.det()==1 and T.T*I*T==I
p=read('campaign-code/theory409/integral-history/curve-work2-v1.json')['new_nontrivial_compact_adapter'];P=matrix(ZZ,p['cycle_map']);M=matrix(ZZ,p['target_deck_matrix']);assert P*T==M*P and P.smith_form()[0].diagonal()==[1]*4
assert (T.T*T.T-T.T+1)*P.T==0
B=-P*I.inverse()*P.T;G=-B*(2*M.T-1);assert G==G.T;minor=[G[:i,:i].det() for i in range(1,5)];assert minor==[12,108,864,5184];assert B.change_ring(ZZ).smith_form()[0].diagonal()==[2,2,12,12]
# Hostile variance fails positivity; so raw homology form is not the dual cup matrix.
assert P*I*P.T!=B
out['Hodge']={'rank':P.rank(),'integral_surjectivity':True,'pure_primitive6':True,'independently_rebuilt_ribbon_det':int(I.det()),'cup':enc(B),'Smith':[2,2,12,12],'positive_minors':list(map(int,minor)),'elliptic_degrees':[int(B[0,1]),int(B[2,3])],'wrong_variance_rejected':True}
print('PASS Hodge actual lattice, independent ribbon, variance and type2,12',flush=True)
# Independently evaluate every GM polynomial certificate and b3 primitive.
L=PolynomialRing(QQ,'l');l=L.gen();K=L.fraction_field();R=PolynomialRing(K,'t');t=R.gen();vel=[0,QQ(1)/10,-QQ(1)/10,QQ(1)/5,0];f=prod(t-i-l*vel[i] for i in range(5));ft=f.derivative();fl=R([a.derivative() for a in f]);de=read('campaign-code/theory410/analytic/curve-derham-output-v1.json'); gm=0
for block in de['connection_blocks']:
 q=block['q'];mat=matrix(K,block['matrix'])
 for cert in block['exact_certificates']:
  j=cert['j'];b=R(cert['primitive_numerator']);red=R(cert['reduced_polynomial']);n=-QQ(q)/6*t**j*fl
  assert n==red*f+b.derivative()*f-QQ(q)/6*b*ft
  assert vector(K,[red[k]for k in range(4)])==mat.column(j);gm+=1
for row in de['historical_b3_reduction']:
 j=row['j'];h=R(row['primitive_h_times_v']);red=sum(K(a)*t**k for k,a in enumerate(row['q5_basis_coefficients']));assert ((t-2)/2)**j*f==red+h.derivative()*f+h*ft/6
holo=[(q,j)for q in range(1,6)for j in range(4)if 5*q-6*j-7>=0];assert len(holo)==10 and sum(q==5 for q,j in holo)==4 and sum(q==1 for q,j in holo)==0
assert f.discriminant()(5)==0
out['deRham']={'GM_columns':gm,'b3_primitive_checks':4,'holomorphic_pairs':holo,'discriminant_hostile_lambda5':True}
# Actual mixed Eplus map: equation plus its differential, in cubic function field.
K=NumberField(PolynomialRing(QQ,'c').gen()**3-3,'c');c=K.gen();F=FunctionField(K,'x');x=F.gen();W=PolynomialRing(F,'w');E=F.extension(W.gen()**3-x*(x*x-1)*(x*x-4),'w');w=E.gen();x=E(x)
a=(w*w+c*c*x*x)/(c*x*w);b=(x**4-4)*(w+c*x)/(c*c*x*w*w)
assert b*b==(a+2)*(a**3-3*a+K(10)/3)
dw=(5*x**4-15*x*x+4)/(3*w*w);da=sum(E(z.derivative())*w**i+E(z)*i*w**(i-1)*dw for i,z in enumerate(a.list()))
assert da/b==2*c/(3*w)-2*c*c*x/(3*w*w)
out['mixed_map']={'equation_verified':True,'differential_verified':True,'characters':[2,4],'degree8':'degree2 times inherited degree4; latter retained input, not recomputed','combined_rank4':'pure primitive versus even disjoint support; integral pair marking absent'}
print('PASS exact deRham and mixed target identity',flush=True)
# Work2: reconstruct receiver from original cubical cycles, verify all saved certificates.
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'independent_exact_v1.py')};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);BW=Ar*diagonal_matrix(weights);S=PolynomialRing(QQ,'s');sv=S.gen();wr=[];energies=[]
for filename in ['work2-transverse-v1.json','work2-transverse-successor-v1.json']:
 z=read('campaign-code/theory410/integral-history/'+filename);u=vector(S,z['scaled324']);lam=vector(S,z['multipliers']);per=vector(S,z['full85_periods']);n=vector(ZZ,z['integer_periods']);rad=S(z['radius']);lo,hi=map(QQ,z['globally_certified_interval']);active=dict(z['active_bounds']);free=[i for i in range(324)if i not in active];grad=2*u+BW.T*lam
 assert A*vector(S,[weights[i]*u[i]for i in range(324)])==per-n
 assert all(grad[i]==0 for i in free)
 for a0 in [lo,hi]:
  assert all(abs(ui(a0))<=rad(a0)for ui in u)
  assert all(sg*grad[i](a0)<=0 and u[i](a0)==sg*rad(a0)for i,sg in active.items())
 norms=[sum(abs(A[i,j])*weights[j]for j in range(324))for i in range(85)]
 boxes=[range(ceil(min((per[i]-norms[i]*rad)(lo),(per[i]-norms[i]*rad)(hi))),floor(max((per[i]+norms[i]*rad)(lo),(per[i]+norms[i]*rad)(hi)))+1)for i in range(85)]
 sectors={tuple(v)for v in product(*boxes)if sum(v[:81])==0};assert sectors=={tuple(v['integer_periods'])for v in z['all_sector_duals']} and len(sectors)==81
 for row in z['all_sector_duals']:
  y=vector(QQ,row['dual']);nn=vector(ZZ,row['integer_periods']);gap=y*(per-nn)-rad;assert gap==S(row['gap']);assert sum(abs(v)*weights[j]for j,v in enumerate(A.T*y))<=1;assert gap(lo)>=0 and gap(hi)>=0
 for row in z['all80_secondary_gaps']:
  gap=S(row['gap']);assert gap.degree()<=2 and gap[2]<=0 and gap(lo)>0 and gap(hi)>0
 E0=u*u;assert E0==S(z['energy']);energies.append(E0);wr.append({'file':filename,'interval':[str(lo),str(hi)],'full_equations':85,'variables':324,'integer_sectors':81,'secondary_gap_bounds':80,'all_endpoints_exact':True})
wall=QQ(read('campaign-code/theory410/integral-history/work2-phase-gap-v1.json')['wall']);delta=energies[0]-energies[1];co=delta[2];assert co>0 and delta==co*(sv-wall)**2
out['Work2']={'branches':wr,'energy_improvement_coefficient':str(co),'successor_old_gap_is_valid_lower_bound':'competitor support minus old energy <= competitor support minus new energy since exact delta>=0','phase_wall_not_primal_infeasibility':True}
print('PASS exact Work2 85x324 KKT, all81 sectors and80 gaps on both branches',flush=True)
# New signed repair: reconstruct integral homology, not just check displayed torsion fillers.
r=read('campaign-code/theory410/integral-history/signed-second-repair-v1.json.gz');signed=[]
for row in r['rows']:
 maps=[matrix(ZZ,*v['shape'],{(i,j):x for i,j,x in v['entries']})for v in row['maps']];assert maps[0]*maps[1]==0 and maps[1]*maps[2]==0;hs=[]
 for k in range(3):
  d=maps[k];nextd=maps[k+1] if k<2 else matrix.zero(ZZ,d.ncols(),0);ker=d.right_kernel_matrix().T;im=matrix(ZZ,ker.solve_right(nextd));diag=im.smith_form()[0].diagonal();h={'degree':k+2,'free_rank':ker.ncols()-im.rank(),'torsion':[int(abs(a))for a in diag if abs(a)>1]};saved=row['homology'][k];assert all(h[x]==saved[x]for x in h);hs.append(h)
 signed.append({'internal_degree':row['internal_degree'],'homology':hs})
out['signed']=signed;print('PASS independent Smith homology new signed strands7,8',flush=True)
# Reconstruct cap separator directly from original simplices and oriented tensor boundaries.
a=read('campaign-code/theory407/integral-history/whisker-sphere-v1.json');simp={int(k):[tuple(z)for z in v]for k,v in a['simplices'].items()};old={tuple(r[:4]):r[4]for r in a['tensor_homotopy_H3']};caps={tuple(r[:4]):r[4]for r in read('campaign-code/theory408/integral-history/cap-coherence-v1.json')['caps_h3']};sets=[set([0,1,2,12]),set([9,10,11,13])]
def forbidden(z):a,i,b,j=z;return any(set(simp[a][i])<=v and set(simp[b][j])<=v for v in sets)
def bd(z):
 a,i,b,j=z;terms={}
 if a:
  for k in range(a+1):terms[(a-1,simp[a-1].index(simp[a][i][:k]+simp[a][i][k+1:]),b,j)]=(-1)**k
 if b:
  for k in range(b+1):terms[(a,i,b-1,simp[b-1].index(simp[b][j][:k]+simp[b][j][k+1:]))]=(-1)**(a+k)
 return terms
allowed=[(2,i,2,j)for i in range(len(simp[2]))for j in range(len(simp[2]))if not forbidden((2,i,2,j))];sep=(1,4,2,6);assert forbidden(sep);assert all(bd(z).get(sep,0)==0 for z in allowed);assert caps.get(sep,0)-old.get(sep,0)==1
out['cap']={'allowed_degree4_columns':len(allowed),'separator':list(sep),'boundary_values_all_zero':True,'residual':1,'support':'W and H4 vanish on same-cap squares; their support lies in complement'}
# Intrinsic Nygaard changed coordinates beyond producer sample; exact finite-ring kernel enumeration.
ny=[]
for prec in [1,3,5]:
 for i in [1,3,6]:
  for q in [QQ(2)/9,QQ(71)/9]:
   for n in [0,3,6,8]:
    j=floor(3*q/10);np=3*n+j;u=factorial(np)//factorial(n)//3**n;assert u.valuation(3)==0;power=max(n-i,0);coef=3**power*u;mod=3**prec;kernel=[k for k in range(mod)if coef*k%mod==0];assert len(kernel)==3**min(prec,power);assert all(k%3**max(prec-power,0)==0 for k in kernel);ny.append([prec,i,str(q),n,len(kernel)])
assert (81*6//9)%81==54
out['Nygaard']={'changed_exact_kernel_coordinates':len(ny),'rows':ny,'ambient_zero_hostile_result':54,'derived_comparison_authority':'exact BMS2 theorem_structure_Acrys plus retained canonical E and qrsp input; no ordinary Witt identification'}
(D/'independent-exact-output-v1.json').write_text(json.dumps({'schema':'Theory410BreadthIndependentExact-v1','checks':out,'automatic_promotions':0},indent=2,default=int)+'\n')
print('PASS all independent exact kernels',flush=True)
