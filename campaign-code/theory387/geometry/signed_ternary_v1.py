"""Changed signed actual squares/cubes; complete geometric arity-three identity."""
from pathlib import Path
import runpy,json,gzip,itertools,math
P=Path(__file__).parent;S=runpy.run_path('campaign-code/theory386/integral-history/sevenary_sparse_v1.py');F,defect,bd,acc=[S[k]for k in('F','defect','bd','acc')]
s=Path('campaign-code/theory386/integral-history/sevenary_descent_v1.py').read_text();exec(s[s.index('def project'):s.index('c=((2,2,2,0)')],globals())
chars=[(-1,1,1,1),(1,-1,1,1),(1,1,1,-1)];rows=[]
for m in(2,3):
 for axes in[(0,3),(0,1,3)]:
  c=((2,1,0,2),axes);cells={c};todo=[c]
  while todo:
   for f in bd(todo.pop()):
    if f not in cells:cells.add(f);todo.append(f)
  outs=[]
  for cell in sorted(cells):
   z=project(F(3,cell,m),chars);u=project(defect(3,cell,m),chars);lhs=localbd(z,chars);source={}
   for face,v in bd(cell).items():
    for cs,w in project(F(3,face,m),chars).items():acc(source,cs,v*w);acc(lhs,cs,-v*w)
   assert lhs==u
   outs.append(dict(cell=cell,F3=S['encode'](z),source_F3_boundary=S['encode'](source),all_lower_terms=S['encode'](u),omitting_source_term_fails=bool(source),F2_terms_retained=True))
  sourcechar=tuple(math.prod(ch[i]for ch in chars)**m for i in range(4));base=project(F(3,c,m),chars)
  for i in range(4):
   p=list(c[0]);p[i]+=3;assert project(F(3,(tuple(p),axes),m),chars)=={k:v*sourcechar[i]for k,v in base.items()}
  rows.append(dict(power=m,axes=axes,source_character=sourcechar,cells=outs,all_faces=True,all_deck_axes=True))
out=dict(schema='Theory387SignedFullGeometricThird-v1',target_characters=chars,rows=rows,identity='dF3-F3d=(Delta tensor1-1 tensorDelta)F2+(F2 tensorF1-F1 tensorF2)Delta, with graded tensor signs and merged characters',sevenary_comparison='F1,F2,F3 are literally the same arity truncation of the same universal-cover recursive F_n used in Theory387 nonuniform F7. The map is inclusion of truncated coderivation components; it is not an arity-lowering chain map between different tensor powers.',original_EML_bar_K3_and_H2_comparison_completed=False,precise_missing_source_operand='Actual signed original EML bar K on length3 and coefficient-compatible H2, bound to the same original primitive projection; F3d supplies the geometric source-cell term but is not that K3.',automatic_promotions=0)
(P/'signed-full-geometric-third-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('PASS',[len(r['cells'])for r in rows],flush=True)
