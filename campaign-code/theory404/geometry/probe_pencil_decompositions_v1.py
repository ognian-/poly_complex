import json,pathlib
P=pathlib.Path(__file__).parent
x=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'))
roots=x['all_root_coordinates'];target=[1,0,0,0,1,0,0,0]
assert len(roots)==240
rows=[]
for i,a in enumerate(roots):
 for j in range(i+1,len(roots)):
  b=roots[j]
  if [int(a[k])+int(b[k])for k in range(8)]==target:rows.append({'root_indices':[i,j],'first_coordinates':list(map(int,a)),'second_coordinates':list(map(int,b))})
assert len(rows)==7
out={'schema':'Theory404ConicPencilRootDecompositions-v1','target':'d0+d4','target_coordinates':target,'ordered_original_root_indices':[48,6],'decompositions':rows,'fibre_class':'2h+d0+d4','square':0,'h_degree':4,'automatic_promotions':0}
(P/'pencil-root-decompositions-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS seven root pair decompositions')
