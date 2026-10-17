import json,hashlib,pathlib,fractions,subprocess
D=pathlib.Path(__file__).parent;files=['plane-inverse-matrices-v1.json','octic-moving-planes-output-v1.json','octic-normalization-qualification-v1.json'];pins=[]
for n in files:
 b=(D/n).read_bytes();pins.append(dict(name=n,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
(D/'plane-service-dependencies-v1.json').write_text(json.dumps(dict(pins=pins),indent=2)+'\n');(D/'requests').mkdir(exist_ok=True)
r=json.load(open(D/files[1]))['basis'];Q=fractions.Fraction;base=dict(schema='Theory429OcticPlaneRequest-v1',receiver='native-octic-primitive-original64',marked64_coefficients=r[0]['original64_weights'],s='0',t='0');changed=dict(base,marked64_coefficients=[str(Q(a)*2-Q(b)/3)for a,b in zip(r[0]['original64_weights'],r[4]['original64_weights'])],s='1/3',t='-1/2');bad=dict(base,marked64_coefficients=['1']+['0']*63);cases={'plane-positive':base,'plane-changed':changed,'plane-hostile-outside':bad,'plane-hostile-schema':dict(base,receiver='full-uncorrected-original64'),'plane-hostile-parameter':dict(base,s='2'),'plane-hostile-noncanonical':dict(base,s='0/2'),'plane-hostile-size':dict(base,marked64_coefficients=['0']*63)};rows=[]
for name,q in cases.items():
 p=D/'requests'/(name+'-v1.json');p.write_text(json.dumps(q,indent=2)+'\n');out=subprocess.run(['python3','-B',str(D/'octic_plane_service_v1.py'),str(p)],capture_output=True,text=True);(D/(name+'-output-v1.json')).write_text(out.stdout);rows.append(dict(case=name,exit_code=out.returncode,status=json.loads(out.stdout)['status']));assert out.returncode==(0 if name in ['plane-positive','plane-changed'] else 2),rows[-1]
(D/'plane-service-validation-v1.json').write_text(json.dumps(dict(status='PASS',rows=rows,automatic_promotions=0),indent=2)+'\n');print(rows)
