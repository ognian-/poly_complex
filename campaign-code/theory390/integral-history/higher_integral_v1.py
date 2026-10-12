from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction as Q
import json,gzip,runpy
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent
def save(n,o):
 o.update(automatic_promotions=0);(D/(n+'.json')).write_text(json.dumps(o,sort_keys=True,indent=2,default=int)+'\n')
S=runpy.run_path('campaign-code/theory386/integral-history/signed_composition_v1.py');C,bdy=S['C'],S['bdy'];ch=[-1,1,1,1];N2=S['cells'](2);rect=[]
for m,n in[(3,5),(7,4)]:
 v=vector(ZZ,N2);addresses=[]
 for i,j in product(range(3*m),range(3*n)):
  a=C.cell_address((i%3,j%3,0,0),(0,1));sg=(-1)**(i//3);v[a]+=sg;addresses.append([i,j,a,sg])
 r=bdy(2,ch)*v;assert bdy(1,ch)*r==0
 rect.append(dict(exponents=[m,n],actual_original_word='[a^(3m),b^(3n)]',lifted_rectangular_faces=addresses,v=[[i,int(a)]for i,a in enumerate(v)if a],boundary=[[i,int(a)]for i,a in enumerate(r)if a]))
save('actual-word-two-three-cell-extension-v1',dict(schema='Theory390ActualWord23Extension-v1',tests=[3,16],rectangles=rect,geometric_construction='Attach q along the actual original rectangle boundary word, and attach t along the sphere obtained by gluing the new q disk to the original subdivided rectangle with reverse orientation. Thus dq=dv and dt=q-v. The signed local system extends because the commutator has trivial monodromy.',contraction='p(q)=v,p(t)=0,p(original)=identity; h(q)=t and h(original)=h(t)=0. Onq,dh=q-v; ont,hd=t; onoriginal bothzero. Hence dh+hd=id-ip overZ with the displayed original-cell incidence coefficients. Tensoring with any coefficient module preserves this free chain homotopy.',coherence='For two copies q1,q2 with fillersv1,v2, the difference comparison q1-q2-(v1-v2)=d(t1-t2). This is actual degree3 coherence on these original addressed rectangles; no arbitrary sevenary source higher map follows.',remaining='The specified elementary23-cell attachments are realized. Universal source resolution and all original sevenary higher incidence maps remain pending.'))
# Fresh degree5 syzygies, with primitive integral kernel and previous-degree generation.
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={};exec(s[s.index('def mons(d)'):s.index('As={};Ks={}')],{'Counter':Counter},ns)
# Functions need one common globals dictionary.
ns={'Counter':Counter};exec(s[s.index('def mons(d)'):s.index('As={};Ks={}')],ns);mons,pmul,mul,rels=[ns[k]for k in('mons','pmul','mul','rels')]
As={};Ks={}
for d in[4,5]:
 mm=mons(d);cols=[mul({m:1},r)for r in rels for m in mons(d-2)];As[d]=matrix(ZZ,len(mm),len(cols),[[p.get(m,0)for p in cols]for m in mm]);Ks[d]=As[d].right_kernel_matrix()
b4,b5=mons(2),mons(3);cols=[]
for row in Ks[4].rows():
 for unit in mons(1):
  v=vector(ZZ,5*len(b5))
  for ri in range(5):
   for j,m in enumerate(b4):
    e,sg=pmul(unit,m);v[ri*len(b5)+b5.index(e)]+=sg*row[ri*len(b4)+j]
  assert As[5]*v==0;cols.append(v)
km=Ks[5].row_module();T=matrix(ZZ,[km.coordinate_vector(v)for v in cols]).transpose();sn=T.smith_form()[0];diag=[abs(int(a))for a in sn.diagonal()if a]
save('schreyer-degree5-overlap-v1',dict(schema='Theory390SchreyerDegree5-v1',tests=[5],A5=[list(r)for r in As[5]],K5=[list(r)for r in Ks[5]],degree4_times_variables_in_K5=[list(r)for r in T],smith=diag,new_free_rank=Ks[5].nrows()-T.rank(),torsion=[a for a in diag if a>1],proof='All cubic monomial multiples of the five literal skew-quadratic relations were enumerated with yx=-xy. The saturated integer kernel was computed before multiplying the complete degree4 kernel by x,y,z. The Smith quotient is integral, not a field-leading-term inference.',remaining='Degree5 supplies the next finite syzygy layer. Exterior degree5 iszero, so these generators still require actual original higher target cells to extend the known low-degree map.'))
# Nested next Jacobi overlap with actual normalized fillers.
s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);sub,faces,add,br,var,f3=[ns[k]for k in('sub','faces','add','br','var','f3')]
x,y=var('x'),var('y');F=br(x,var('Z1'));Z=sub(F,f3[0])
def nested(P):return add(add(br(x,br(x,br(y,P))),br(x,br(y,br(x,P))),-2),br(y,br(x,br(x,P))))
left=nested(Z);right=br(br(x,br(x,y)),Z);fill=nested(F);assert left==right and sub(fill,f3[0])==left and all(not sub(fill,f)for f in f3[1:])and all(not sub(left,f)for f in faces)
enc=lambda p:[[list(w),int(c)]for w,c in sorted(p.items())]
save('weight14-nested-overlap-v1',dict(schema='Theory390NestedIntegralOverlap-v1',tests=[4],identity='ad_x² ad_y(Z)-2 ad_x ad_y ad_x(Z)+ad_y ad_x²(Z)=ad_[x,[x,y]](Z)',cycle=enc(left),actual_filler=enc(fill),term_count=len(left),coefficient_content=1,normalized_faces_checked=True,remaining='This next nested critical overlap has an actual existing-source filler and integer coefficient1. It does not establish universal confluence, the entire next bidegree kernel, or the original marked higher-cell attachment.'))
old=json.load(open('campaign-code/theory389/integral-history/cylinder-tube-realization-v1.json'));base=json.load(gzip.open('campaign-code/theory388/integral-history/five-fibre-partition-v1.json.gz','rt'))['five_disjoint_cylinders'][0];kap=Q(1,32*17);B=49;r=Q(old['common_tube_radius']);head=base['fine_state']['head'];conditions={int(k):v for k,v in base['initial_cylinder'].items()};extra=set(range(head-12,head+12))-set(conditions);conditions.update({i:0 for i in extra});conditions[-10]=1
bound=kap*24/Q(B**11)+2*kap/Q(B**11);assert bound<r
mass=Q(base['unconditional_mass'])*Q(4,9)*Q(5,9)**(len(extra)-1)
save('new-cylinder-from-uncovered-remainder-v1',dict(schema='Theory390UncoveredCylinderRoute-v1',tests=[6],initial_conditions=conditions,changed_unvisited_bit=-10,bernoulli_disclosure_mass=str(mass),physical_distance_bound_both_endpoints=str(bound),tube_radius=str(r),proof='The old six cylinders all fix bit-10=0 in this fibre. Set it to1, keep the enlarged depth12 prefix fixed, and leave deeper tails free. Work-bit digits differ by24. At source head1 the changed digit is at depth11; after the next right move its left-stack depth is12. The remaining depth12 tails enlarge by at most49 under one branch, giving the conservative displayed bound. Thus this genuinely new positive cylinder in the old uncovered remainder lies in both existing endpoint tubes and inherits the route jets.',measure_guard='The exact positive mass is for the declared Bernoulli disclosure measure p(0)=5/9,p(1)=4/9. It is not asserted to equal the actual physical density integral; the analytic lane supplies that separate comparison.',remaining='This adds a nonempty portion of the old remainder with actual clearance. It does not cover the full original event or supply its physical-volume selector.'))
print('actual23cells, degree5',As[5].dimensions(),'Smith',diag,'nestedterms',len(left),'newcylindermass',mass)
