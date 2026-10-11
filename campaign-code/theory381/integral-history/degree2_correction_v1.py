"""Non-top degree integral correction on original X3; exact next-coboundary constraint."""
from pathlib import Path
from fractions import Fraction as F
import runpy,json
M=runpy.run_path('campaign-code/theory380/integral-history/cubical_power_homotopy_v1.py')
D=Path(__file__).resolve().parent;delta=M['delta'];add=M['add']
def center(x):return x-((x+F(1,2)).numerator//(x+F(1,2)).denominator)
def enc(c):return [[i,str(x)]for i,x in sorted(c.items())if x]
rows=[]
for seed in [381,382]:
 face=seed%486;edges=[(i,delta({i:1},1,0).get(face,0))for i in range(324)];edges=[(i,v)for i,v in edges if v];h={edges[0][0]:F(2*edges[0][1],5),edges[1][0]:F(edges[1][1],5)};J={(face+19)%486:2};f=add((J,1),(delta(h,1,0),1));df=delta(f,2,0);assert df==delta(J,2,0)and df
 nearest={i:int(x-center(x))for i,x in f.items()if x-center(x)};defect=add((df,1),(delta(nearest,2,0),-1));assert defect
 r=F(3,5);g=J;assert delta(g,2,0)==df;norm=max(abs(f.get(i,F())-g.get(i,0))for i in range(486));assert norm==r
 rounded_h={i:int(x-center(x))for i,x in h.items()if x-center(x)};source_g=add((J,1),(delta(rounded_h,1,0),1));source_norm=max(abs(f.get(i,F())-source_g.get(i,0))for i in range(486));assert delta(source_g,2,0)==df and source_norm<=2
 rows.append(dict(seed=seed,input=enc(f),primitive=enc(h),original_integral_lift=enc(J),actual_nonzero_next_coboundary=enc(df),nearest_integer=enc(nearest),nearest_integer_coboundary_defect=enc(defect),optimal_integer_correction=enc(g),optimal_radius=str(norm),source_rounded_primitive_correction=enc(source_g),source_rounding_radius=str(source_norm),lower_proof='All coefficients lie in(1/5)Z. Any error radius below3/5 forces the unique nearest integer in every cell; its displayed nonzero coboundary defect excludes it. Exact displayed g attains3/5.'))
(D/'degree2-correction-v1.json').write_text(json.dumps(dict(schema='Theory381OriginalDegree2Correction-v1',rows=rows,original_cell_counts=[81,324,486,324],nonzero_next_differential=True,automatic_promotions=0),indent=2))
print([(r['seed'],r['optimal_radius'],r['source_rounding_radius'])for r in rows])
