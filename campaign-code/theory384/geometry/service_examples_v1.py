import json,subprocess,pathlib
P=pathlib.Path(__file__).parent;rows=[]
for name,code,pos,chg,hostile in [
 ('character-energy','character_energy_v1.py',dict(schema='Theory384CharacterEnergyInput-v1',measure=['1/2','1/6','1/6','1/6'],energy_weights=['1/2','1/6','1/6','1/6'],character='zeta6,1,-1,1',requested_geometry='cellular-local-system'),{'measure':['1/4']*4,'energy_weights':['1/4']*4},{'requested_geometry':'smooth-hyperbolic-surface'}),
 ('proper-rees','proper_rees_v1.py',dict(schema='Theory384ProperReesInput-v1',a=-1,b=0,resolution='blowup-infinity-zero',full_boundary=True,claim_irreducible_resolved_fibre=False),{'a':2,'b':3},{'claim_irreducible_resolved_fibre':True})]:
 for kind,x in [('positive',pos),('changed',pos|chg),('hostile',pos|hostile)]:
  f=P/f'{name}-{kind}-input-v1.json';f.write_text(json.dumps(x));r=subprocess.run(['python',str(P/code),'--input',str(f)],capture_output=True,text=True);(P/f'{name}-{kind}-output-v1.json').write_text(r.stdout);assert r.returncode==(2 if kind=='hostile' else 0),(r.stdout,r.stderr);rows.append(dict(service=name,kind=kind,returncode=r.returncode))
(P/'direct-service-calls-v1.json').write_text(json.dumps(rows,indent=2));print('PASS',len(rows))
