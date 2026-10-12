from pathlib import Path
import sys,json,runpy,copy
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P));rows=[]
for name,file,changes,bad in [('gamma-square','gamma_normalizer_square_v1.py',{'sampler.reciprocal_shape':96},{'event_eta':'1/4'}),('ruled371','ruled_original371_v1.py',{'base_y':'1/32'},{'field':'characteristic3'})]:
 run=runpy.run_path(str(P/file))['run'];d=json.load(open(P/(name+'-input-v1.json')))
 for role,ch in [('primary',{}),('changed',changes),('hostile',bad)]:
  x=copy.deepcopy(d)
  for k,v in ch.items():
   if '.'in k:a,b=k.split('.');x[a][b]=v
   else:x[k]=v
  try:o=run(x);rejected=False
  except (ValueError,TypeError,KeyError)as e:o={'status':'rejected','reason':str(e)};rejected=True
  o.update(automatic_promotions=0,native_ports=0);(P/f'validation-{name}-{role}-input-v1.json').write_text(json.dumps(x,indent=2));(P/f'validation-{name}-{role}-output-v1.json').write_text(json.dumps(o,indent=2));rows.append(dict(service=name,role=role,status=o['status'],passed=rejected==(role=='hostile')))
  if role=='primary':(P/(name+'-output-v1.json')).write_text(json.dumps(o,indent=2))
  print(name,role,o['status'],flush=True)
assert all(r['passed']for r in rows);(P/'final-targeted-validation-results-v1.json').write_text(json.dumps(dict(rows=rows,passed=True,automatic_promotions=0),indent=2))
