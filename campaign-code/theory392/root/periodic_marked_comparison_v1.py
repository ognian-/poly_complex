"""Compare the new retained normal H1 with actual original degree3 marks."""
from pathlib import Path
from itertools import combinations,product
import sys,json
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'apoly'));import theory348_integral as C

def main():
 rows=[]
 for axes in combinations(range(4),3):
  # Ordered cellular external product of the three oriented normal cycles.
  z={}
  for pos in product(range(3),repeat=3):
   o=[0]*4
   for a,x in zip(axes,pos):o[a]=x
   z[C.cell_address(tuple(o),axes)]=1
  assert C.boundary(3,z)=={}
  original=C.coordinate_inclusion(3,{axes:1});assert z==original
  coords=C.coordinate_projection(3,z);assert coords=={axes:1}
  coeff=C.top_coordinates(z);assert coeff=={('torus',axes):1}
  rows.append(dict(axes=list(axes),normal_cycle_factors=3,actual_chain=[[a,v] for a,v in sorted(z.items())],matched_original85_row=81+C.AXIS_SETS[3].index(axes),primitive_harmonic_coordinate=1,boundary_zero=True))
 out=dict(schema='Theory392PeriodicMarkedComparison-v1',automatic_promotions=0,rows=rows,degree_guard='One closed normal direction suppliesH1; comparison to degree3 requires the explicit ordered external product of three such cycles.',retained_85_periods='The four products equal the four harmonic marked cycles, retaining all81boundary-star marks separately. They do not supply the missing full85/95 geometric attachment.',authority='Exact actual signed cell comparison; no new claim that the already recorded harmonic cycles are newly discovered.')
 Path(__file__).with_name('experiments').joinpath('periodic-marked-comparison-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS four actual triple-cycle products equal marked harmonic rows81..84')
if __name__=='__main__':main()
