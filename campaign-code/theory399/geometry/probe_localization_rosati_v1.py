from sage.all import *
from pathlib import Path
import json,hashlib
P=Path(__file__).parent
# Read-only reuse of algebra definitions, not predecessor probe execution.
src=Path('campaign-code/theory387/geometry/cm11_special_orbits_v1.py').read_text(); ns={'__file__':str(P/'probe_localization_rosati_v1.py')}; exec(src.split('# Full 25 dimensional')[0],ns)
one=ns['one'];add=ns['add'];scale=ns['scale'];mon=ns['mon'];mul=ns['mul'];adj=ns['adj'];half=ns['half'];coords=ns['coords'];K=ns['K'];z=ns['z']
D=[one]+[add(mon(k,0),mon(-k,0))for k in range(1,5)]
for j in(1,2):
 for k in range(10):u=mon(k,j);D.append(add(u,adj(u)))
labels=['Theta']+[f'zeta^{k}+zeta^{-k}'for k in range(1,5)]+[f'D({j},{k})'for j in(1,2)for k in range(10)]
curve=lambda f:vector(QQ,[half(mul(a,mul(f,adj(f))))for a in D])
lang=add(one,scale(mon(0,1),-1));v=curve(lang);original=curve(one);assert v[0]==20 and v!=4*original
cms=[curve(add(one,scale(mon(i,0),-1)))for i in range(1,6)]
# Compute full rational span of old and Lang iterates, all defined over F3.
rows=[];fs=[]
for n in range(1,6):
 f=add(one,scale(mon(0,1),-n));rows.append(curve(f));fs.append(f'1-{n}F')
assert matrix(QQ,rows+[original]).rank()==2
# Powers (1-F)^j give full F3 numerical curve space, test dimensions j0..4.
f=one;power=[]
for n in range(5):power.append(curve(f));f=mul(f,lang)
assert matrix(QQ,power).rank()==5
# Galois norm of the five (1-zeta^i) curves is11C on every25 detector.
for i in range(1,6):
 norm=sum((curve(add(one,scale(mon((i*3**j)%11,0),-1))) for j in range(5)),vector(QQ,25))
 assert norm==11*original
out={'schema':'Theory399Full25LangCurveProbe-v1','automatic_promotions':0,'divisor_labels':labels,'Lang_pairing':list(map(str,v)),'original_curve':list(map(str,original)),'CM_five_pairings':[list(map(str,r))for r in cms],'full25_CM_norm_equals_11C_numerically':True,'Lang_powers_0_to4_full25':[list(map(str,r))for r in power],'Lang_power_span_rank':5,'linear_family_1_minus_nF_rank':2,'literal_curves':'((1-F)^n)_*[C], n=0,...,4, defined over F3; multiplicities retained','full_geometric_NS_dimension':25,'F3_numerical_fixed_dimension':5,'integral_Chow_equality':False,'all_arbitrary_CH1_classified':False,'Sage_version':version()}
(P/'full25-lang-curves-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Exact localization support classes on A^3.
ns2={'__file__':str(P/'probe_localization_rosati_v1.py')};exec(Path('campaign-code/theory398/geometry/common_cube_higher_chern_v1.py').read_text().split('first={};second={}')[0],ns2)
wedge=ns2['wedge'];theta=ns2['pulled_theta'];keys=list(Subsets(range(12),4));keys=[tuple(sorted(x))for x in keys]
support=[]
for mask in range(1,8):
 q=theta([i for i in range(3)if mask>>i&1]);q2=wedge(q,q);support.append(vector(ZZ,[q2.get(k,0)//2 for k in keys]))
M=matrix(ZZ,support);signs=vector(ZZ,[(-1)**(3-int(m).bit_count()) for m in range(1,8)]);cube=signs*M
assert M.rank()==7 and cube!=0
assert cube==sum((signs[i]*M[i] for i in range(7)),vector(ZZ,len(keys)))
out={'schema':'Theory399CubeLocalization-v1','automatic_promotions':0,'support_class_rank':7,'support_classes':'m_I^*[point]=m_I^*(theta^2/2), seven nonempty I','cube_coordinates_in_support_span':list(map(int,signs)),'compact_cube_nonzero':True,'common_open_restriction_zero_in_rational_H4':True,'reason':'All m_I(W5) contained in punctured surface U5 and H4(U5,Q)=0; equivalently each displayed class supported on deleted fibre. Mixed alpha=(1,zeta5,2+zeta5) pulls this exact identity back.','integral_target_guard':'Integral cohomology restriction also zero since H4(U5,Z)=0; this does not assert Chow-rational equivalence on W5.','support_span_smith':list(map(int,M.elementary_divisors())),'higher_monic_ideal_map_supplied':False,'positive_control':'Compact class nonzero before localization; first-Chern cube zero for different reason.'}
(P/'cube-localization-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full25 Lang span5 and exact cube localization')
