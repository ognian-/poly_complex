from pathlib import Path
from collections import Counter
from itertools import product
import json,gzip,sys
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent
save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2,default=int)+'\n')
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons(d)'):s.index('As={};Ks={}')],ns);mons,pmul,mul,rels=[ns[k]for k in('mons','pmul','mul','rels')]
As={};Ks={}
for d in[6,7]:
 mm=mons(d);cols=[mul({m:1},r)for r in rels for m in mons(d-2)];As[d]=matrix(ZZ,len(mm),len(cols),[[p.get(m,0)for p in cols]for m in mm]);Ks[d]=As[d].right_kernel_matrix()
b6,b7=mons(4),mons(5);cols=[]
for row in Ks[6].rows():
 for unit in mons(1):
  v=vector(ZZ,5*len(b7))
  for ri in range(5):
   for j,m in enumerate(b6):
    e,sg=pmul(unit,m);v[ri*len(b7)+b7.index(e)]+=sg*row[ri*len(b6)+j]
  assert As[7]*v==0;cols.append(v)
km=Ks[7].row_module();T=matrix(ZZ,[km.coordinate_vector(v)for v in cols]).transpose();diag=[abs(int(a))for a in T.smith_form()[0].diagonal()if a]
sys.path.insert(0,'apoly');import theory348_integral as C
lab=C.top_labels()[0];z=C.top_basis()[lab];obs=C.top_dual()[lab];assert not C.boundary(3,z) and C.evaluate(obs,z)==1
save('degree7-integral-marked-comparison-v1',dict(schema='Theory392Degree7Integral-v1',tests=[5],A7=list(map(list,As[7].rows())),K7=list(map(list,Ks[7].rows())),products_in_K7=list(map(list,T.rows())),smith=diag,free=Ks[7].nrows()-T.rank(),torsion=[d for d in diag if d>1],actual_mark=lab,actual_top_cycle=sorted(z.items()),actual_dual=sorted(obs.items()),nonzero_comparison='On the actual two-step syzygy complex K7->F_rel, send the first free saturated kernel basis generator to the displayed original integral3cycle, other kernel basis generators to0, and F_rel to0 in degree2. The source differential maps K7 into F_rel and target d3 kills the displayedcycle, so this is a nonzero shifted integral chain map. Its marked evaluation is1. No extension over incoming higher syzygies or spherical representative is inferred.',comparison_higher_extension_pending=True,hostile='The map is not the zero exterior receiver; dividing by2/10/20 to construct bases or confusing a chain cycle with a spherical map is rejected.'))
print('degree7 kernel',Ks[7].nrows(),'smith units',diag.count(1),flush=True)
# Exact simplicial-Lie overlap comparison on the actual retained faces/degeneracies.
s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);sub,faces,add,br,var,f3,sg,G3=[ns[k]for k in('sub','faces','add','br','var','f3','sg','G3')]
A,B=sub(var('Z0'),f3[0]),sub(var('Z1'),f3[0]);F=br(var('Z0'),var('Z1'));alt=br(sub(A,sg[0]),sub(B,sg[1]))
for i in[2,1,0]:alt=add(alt,sub(sub(alt,f3[i+1]),sg[i]),-1)
alt={w:-c for w,c in alt.items()};cycle=br(A,B);assert sub(alt,f3[0])==cycle and all(not sub(alt,f)for f in f3[1:]);diff=add(F,alt,-1);assert diff and all(not sub(diff,f)for f in f3)
enc=lambda p:[[list(w),int(c)]for w,c in sorted(p.items())]
out=dict(schema='Theory392TwoIndependentNormalizedFillings-v1',tests=[4],first=enc(F),second=enc(alt),difference=enc(diff),second_formula='-P3([s0 A,s1 B]), A=d0Z0,B=d0Z1; P3=(1-s0d1)(1-s1d2)(1-s2d3)',same_boundary=enc(cycle),difference_normalized_degree3_cycle=True,normalized_degree4_fill_attempt='The degree3 difference is now an explicit nonzero normalized cycle. An actualdegree4filler must map underd0 to this completecycle and vanishunder d1..d4; an arbitrary namedgenerator is not a proof.',source20='This freeLie overlap does not replace the original filteredSL2 incomingd2 producer.',automatic_promotions=0)
(D/'two-independent-fillings-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('overlap first,second,difference terms',len(F),len(alt),len(diff),flush=True)
