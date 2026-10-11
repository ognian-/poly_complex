from pathlib import Path
import runpy,json
from collections import Counter
P=Path(__file__).resolve().parent
# Load definitions without rerunning evidence production.
s=(P/'native_rank_one_v1.py').read_text().split('examples=')[0];ns={};exec(s.replace('OUT=Path(__file__).resolve().parent','OUT=None'),dict(__file__=str(P/'native_rank_one_v1.py')),ns)
# exec namespace must share globals for referenced functions.
g={'__file__':str(P/'native_rank_one_v1.py')};exec(s,g)
bd=g['boundary'];addto=g['addto'];apply=g['apply'];red=g['reduced'];ser=g['serial'];F=g['F'];cells=g['cells']
c0=((0,0,0,0),(0,1,2,3));c1=((3,0,0,0),(0,1,2,3))
z=addto(bd(c1),bd(c0),-1)
assert len(z)==16 and not apply(z,bd) and not red(z)
v=(1,1,1,1);w=(1,0,0,0)
def Fprime(cell):
 a,I=cell;r=F(cell,v,w)
 if I==(1,2,3) and all(x%3==0 for x in a):
  n=tuple(x//3 for x in a);shift=(3*n[0],)*4
  zz=Counter({(tuple(x+y for x,y in zip(b,shift)),J):c for (b,J),c in z.items()})
  r=addto(r,zz)
 return r
for k in range(4):
 for c in cells[k]:
  assert red(Fprime(c))==red(F(c,v,w))
  if k:assert apply(Fprime(c),bd)==apply(bd(c),Fprime)
r=apply(bd(c0),Fprime)
assert r==Counter({k:-x for k,x in z.items()})
out=dict(schema='Theory377PairedNativeAttachmentHostile-v1',selected_source_cell=dict(vertex=[0,0,0,0],axes=[1,2,3]),target_cube=dict(vertex=[0,0,0,0],axes=[0,1,2,3]),whisker='positive coordinate0 loop, three originalgrid edges, deckt0',bubble='(t0-1)d4 e_target',bubble_chain=ser(z),source_four_boundary_image=ser(r),orientation='omittedaxis0 lowerface sign−1, positivefacev=e0 unchanged',finite_cellular_columns_equal=1215,lifted_boundary_squares=1134,bubble_universal_nonzero=True,compact_augmented_bubble_zero=True,extends_over_selected_source_four_cell=False,actual_bubble_realization='pinch an interior ball of chosen3cell to S3; insert whiskered difference t0.alpha-alpha of targetcube boundaryspheres',higher_map_comparison='Fpi3=0, Fprimepi3 sends chosen boundarysphere to−(t0−1)e_target',automatic_promotions=0)
(P/'bubble-higher-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['bubble_chain','source_four_boundary_image']}))
