from pathlib import Path
import json,gzip,subprocess,hashlib,sys,copy
D=Path(__file__).parent;sys.path.insert(0,str(D));import retained_cup_service_v1 as C
rows=[]
# The existing full changed run is retained compressed; subsequent runs use changed partition and conditional mode.
p=D/'partition-output-0-v1.json';v=json.loads(p.read_text());assert v['status']=='PASS';(D/'partition-output-0-v1.json.gz').write_bytes(gzip.compress(p.read_bytes(),mtime=0));p.unlink();rows.append({'input':'partition-valid-0-v1.json','output':'partition-output-0-v1.json.gz','source_steps':v['recorder']['original_steps'],'recorder_steps':v['recorder']['local_steps'],'state_card_sha256':hashlib.sha256(v['original_result']['execution']['source_initialization']['finite_state_count'].encode()).hexdigest()})
for name in ['partition-valid-3-v1.json','partition-valid-dpp-v1.json']:
 r=subprocess.run([sys.executable,str(D/'partition_recorder_v1.py'),'--input',str(D/name)],capture_output=True);v=json.loads(r.stdout);assert r.returncode==0 and v['status']=='PASS';out=name.replace('valid','output')+'.gz';(D/out).write_bytes(gzip.compress(r.stdout,mtime=0));rows.append({'input':name,'output':out,'source_steps':v['recorder']['original_steps'],'recorder_steps':v['recorder']['local_steps'],'state_card_sha256':hashlib.sha256(v['original_result']['execution']['source_initialization']['finite_state_count'].encode()).hexdigest()})
assert len({r['state_card_sha256']for r in rows})==1
base=json.load(open(D/'partition-valid-3-v1.json'));hostiles=[]
for kind in ['duplicatevertex','unsortedblocks','boolvertex','nonpartition','rankdeficient-dpp']:
 z=copy.deepcopy(base)
 if kind=='duplicatevertex':z['partition'][0].append(z['partition'][0][0])
 if kind=='unsortedblocks':z['partition'].reverse()
 if kind=='boolvertex':z['partition'][0][0]=False
 if kind=='nonpartition':z['partition'][0].pop()
 if kind=='rankdeficient-dpp':z.update(mode='conditional-dpp',conditioned_vertices=[0,1])
 p=D/f'partition-hostile-{kind}-v1.json';p.write_text(json.dumps(z)+'\n');r=subprocess.run([sys.executable,str(D/'partition_recorder_v1.py'),'--input',str(p)],capture_output=True,text=True);v=json.loads(r.stdout);assert r.returncode==2 and v['status']=='GUARD_REJECTED';hostiles.append({'kind':kind,'response':v})
# Actual public cochain invocation; changed arbitrary partition and nontrivial mixed degree cup.
g=base['partition'];a=[C.Q((i*3+2)%11-5)for i in range(324)];b=[C.Q((i*5+1)%13-6)for i in range(486)];z={'schema':'Theory411RetainedCupRequest-v1','operation':'cup','partition':g,'coefficient_lattice':'transported-Z','left':{'degree':1,'pair':C.split(1,a,g)},'right':{'degree':2,'pair':C.split(2,b,g)}};p=D/'retained-cup-valid-v1.json';p.write_text(json.dumps(z)+'\n');r=subprocess.run([sys.executable,str(D/'retained_cup_service_v1.py'),'--input',str(p)],capture_output=True,text=True);v=json.loads(r.stdout);assert r.returncode==0 and v['status']=='PASS';(D/'retained-cup-output-v1.json').write_text(json.dumps(v)+'\n')
ch=[]
for kind in ['wrongpair','wronglattice','boolscalar','degreeoverflow']:
 zz=copy.deepcopy(z)
 if kind=='wrongpair':zz['left']['pair']['coarse'][0]='1/7'
 if kind=='wronglattice':zz['left']['pair']=C.split(1,[x+C.Q(1,2)for x in a],g)
 if kind=='boolscalar':zz['left']['pair']['detail'][0]=True
 if kind=='degreeoverflow':zz['left']={'degree':2,'pair':C.split(2,b,g)}
 p=D/f'retained-cup-hostile-{kind}-v1.json';p.write_text(json.dumps(zz)+'\n');r=subprocess.run([sys.executable,str(D/'retained_cup_service_v1.py'),'--input',str(p)],capture_output=True,text=True);v=json.loads(r.stdout);assert r.returncode==2 and v['status']=='GUARD_REJECTED';ch.append({'kind':kind,'response':v})
(D/'service-validation-v1.json').write_text(json.dumps({'schema':'Theory411IntegralPublicServicesValidation-v1','partition_changed_runs':rows,'fixed_program_across_arbitrary_partitions':True,'partition_hostiles':hostiles,'cup_changed_public_input':'retained-cup-valid-v1.json','cup_changed_public_output':'retained-cup-output-v1.json','cup_hostiles':ch,'native_composable':False,'automatic_promotions':0},indent=2)+'\n');print('PASS arbitrarypartition fixedmachine3 runs+5hostiles and actualretainedcup+4hostiles')
