from pathlib import Path
import json,hashlib
D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.resolve().relative_to(Path.cwd().resolve())),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
a=json.load(open(D/'norm-branch-principal-lattice-output-v1.json'));oldpath=Path('campaign-code/theory411/root/marking/norm-principal-data-v1.json');old=json.load(open(oldpath))
a['generator_functions'][:20]=old['generator_functions']
for f in a['generator_functions'][20:]:
 f['literal_factor']=f['formula'];f['polynomial_input']=dict(literal=f['formula'],field='Same i=zeta12^3 in retained commonK192; rational t,u,z,V')
a.update(schema='Theory412NormBranchPrincipalData-v1',receiver='Theory412-actual-common-K192-anti24-35-48-59-branch102-113',implementation_scope='Exact factorized homogeneous functions on36literaldivisors',source_pins=[pin(oldpath),pin(D/'norm-branch-principal-lattice-output-v1.json'),pin(D/'branch-factor-output-v1.json')]+old['source_pins'])
(D/'norm-branch-principal-data-v1.json').write_text(json.dumps(a,indent=2)+'\n')
s=Path('campaign-code/theory411/root/marking/principal_function_service_v1.py').read_text().replace('theory411','theory412').replace('Theory411','Theory412').replace('norm-principal-data-v1','norm-branch-principal-data-v1').replace('anti24-35-48-59','anti24-35-48-59-branch102-113').replace('fixed 24-conic','fixed36-divisor').replace('len(r)==24','len(r)==36').replace('Exactly24','Exactly36').replace('Fixed24anti-conic receiver','Fixed36divisor receiver')
(D/'principal_function_service_v1.py').write_text(s)
print('prepared36divisor constructor')
