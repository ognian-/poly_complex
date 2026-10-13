from pathlib import Path
from itertools import product
from collections import defaultdict
import sys,json,gzip
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent;s=Path('campaign-code/theory396/integral-history/mixed_coherence_v1.py').read_text();ns={};exec(s[s.index('def factor'):s.index('checks=0')],dict())if False else None
exec(s[s.index('def factor'):s.index('checks=0')],globals())
def factor(kind,degree,address,m):
 start=m*address
 if degree==0:return {}if kind=='H'else{((0,start),(0,start)):1}
 walk=list(range(start,start+m))if m>0 else list(range(start-1,start+m-1,-1));sg=1 if m>0 else-1
 if kind=='H':return{((1,p),(1,q)):1 for i,p in enumerate(walk)for q in (walk[i+1:] if m>0 else walk[i:])}
 out={}
 for j in walk:
  keys=[((0,j),(1,j)),((1,j),(0,j+1))]if kind=='A'else[((0,start),(1,j)),((1,j),(0,start+m))]
  for k in keys:out[k]=out.get(k,0)+sg
 return out
checks=0
for m in[-2,-3]:
 for deg in product([0,1],repeat=4):
  if sum(deg)>3:continue
  cell=tuple(zip(deg,[0,1,2,0]))
  for kinds in product('ABH',repeat=4):assert homd(kinds,cell,m)==cubefaces(kinds,cell,m);checks+=1
labels=C.top_labels();dual=C.top_dual();basis=C.top_basis();dual_at={a:[(i,f[a])for i,l in enumerate(labels)if a in(f:=dual[l])]for a in range(324)};rows=[]
for bi,b in enumerate(labels):
 for omitted in range(4):
  kinds=tuple('A'if i==omitted else'H'for i in range(4));pair=defaultdict(int)
  for a,coef in basis[b].items():
   v,axes=C.decode_cell(3,a);cell=tuple((int(i in axes),v[i])for i in range(4))
   for key,q in evaluate(kinds,cell,-2).items():
    left=key[::2];right=key[1::2];la=tuple(i for i,(d,v)in enumerate(left)if d);ra=tuple(i for i,(d,v)in enumerate(right)if d)
    if len(la)!=3 or len(ra)!=3:continue
    sg=(-1)**sum(right[i][0]*left[j][0]for i in range(4)for j in range(i+1,4));x=C.cell_address(tuple(v%3 for d,v in left),la);y=C.cell_address(tuple(v%3 for d,v in right),ra)
    for i,xx in dual_at[x]:
     for j,yy in dual_at[y]:pair[i,j]+=coef*q*sg*xx*yy
  rows.append(dict(input_basis_index=bi,omitted_axis=omitted,nonzero_mark_pairs=[[i,j,v]for(i,j),v in pair.items()if v]))
out=dict(schema='Theory397NegativeSignedMixedOriginalMarks-v1',tests=[16,46],changed_powers=[-2,-3],exact_Hom_differential_checks=checks,all84_by4_input_comparisons=rows,nonzero_original_pair_coefficients=sum(len(r['nonzero_mark_pairs'])for r in rows),negative_power_formula='Use theactualorientedwalk fromma tom(a+1); everyedgehascoefficient-1 and itsweaklyorderedpairHhascoefficient+1, includingthediagonaledgepairsrequiredbyorientationreversal. TensorKoszulandmiddle-shufflesigns areretained. Thisextends theactualmixedparametercube tonegativepowers.',original_period_comparison='For m=-2, evaluateeachtripleH component on everyoneofthe84originalintegralbasiscycles and pairboth3degreeoutputs withall84originalduals. Theactualsignedintegerpaircolumnsare retainedabove; zeroentriesareliteralzeros.',guard='This is mixedparametercubecoherence and itsoriginalmarkedpairing, not the separatebar3 Ainfassociator onanunsuppliednonproductCWdiagonal. Rootowns the latter originalbarservice.',automatic_promotions=0)
with gzip.open(D/'negative-mixed-original-marks-v1.json.gz','wt')as f:json.dump(out,f,sort_keys=True)
print('negativeHomchecks',checks,'markedcoefficients',out['nonzero_original_pair_coefficients'],flush=True)
