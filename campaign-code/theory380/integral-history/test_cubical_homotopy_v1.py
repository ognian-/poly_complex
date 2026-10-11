from pathlib import Path
import runpy,json,time
D=Path(__file__).resolve().parent;M=runpy.run_path(str(D/'cubical_power_homotopy_v1.py'));run=M['execute'];start=time.monotonic();rows=[]
# Seams, both parities and all16 local systems, actual generic sparse cochains.
for ch in range(16):
 for p,q in[(0,0),(0,1),(1,0),(1,1),(1,2),(2,1),(0,3),(3,0)]:
  m=2 if ch%2 else 3;dh=(ch*7+3)%16
  d=dict(schema='CubicalPowerHomotopyInput-v1',power=m,left_degree=p,right_degree=q,left_character=ch,right_character=dh,left=[[i,((i*7+ch)%9)-4]for i in range(0,len(M['CELLS'][p]),13)],right=[[i,((i*11+ch)%7)-3]for i in range(0,len(M['CELLS'][q]),17)])
  r=run(d);rows.append(dict(character=ch,right=dh,degrees=[p,q],power=m,defect_support=len(r['multiplicative_defect']),homotopy_support=len(r['homotopy'])))
  if (ch,p,q)in[(1,1,1),(2,1,2)]:
   stem='positive'if ch==1 else'changed';(D/f'homotopy-{stem}-input-v1.json').write_text(json.dumps(d,indent=2)+'\n');(D/f'homotopy-{stem}-output-v1.json').write_text(json.dumps(r,indent=2)+'\n')
hostiles=[]
for name,edit in [('Boolean',{'power':True}),('float',{'left':[[0,0.5]]}),('overflow',{'left_degree':3,'right_degree':1}),('duplicate',{'left':[[0,1],[0,2]]}),('character',{'left_character':16})]:
 d.update(edit)
 try:run(d);raise AssertionError(name)
 except (ValueError,TypeError)as e:hostiles.append(dict(name=name,error=str(e)))
# Truly isolated hostiles persisted separately from a known positive input.
base=json.loads((D/'homotopy-positive-input-v1.json').read_text())
for name,edit in [('boolean',{'power':True}),('float',{'left':[[0,0.5]]}),('overflow',{'left_degree':3,'right_degree':1})]:
 z=base|edit;(D/f'homotopy-hostile-{name}-input-v1.json').write_text(json.dumps(z,indent=2)+'\n')
(D/'homotopy-tests-v1.json').write_text(json.dumps(dict(schema='Theory380IntegralMultiplicativeHomotopyTests-v1',rows=rows,checks=len(rows),hostiles=hostiles,seconds=time.monotonic()-start,automatic_promotions=0),indent=2)+'\n');print('checks',len(rows),'seconds',time.monotonic()-start)
