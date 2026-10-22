"""Run a named documented verifier against the copied external package."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,time
R=Path(__file__).resolve().parent
package,program=sys.argv[1:3]
relocation=json.loads((R/'relocation-v1.json').read_text())
root=Path(relocation['k3_root'] if package=='k3' else relocation['root'])
sage=program in {'verify_v1.py','verify_plane_sectors_v1.py','reproduce_v1.py'}
if sage:
    command=['/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2',
             '--library-path','/home/ogi-agent/.local/glibc-runtime/usr/lib/x86_64-linux-gnu:/home/ogi-agent/.local/sage-10.9/lib',
             '/home/ogi-agent/.local/sage-10.9/bin/python','-I',str(root/package/program)]
else:command=[sys.executable,'-I',str(root/package/program)]
env=dict(os.environ);env.pop('PYTHONPATH',None);env['PYTHONDONTWRITEBYTECODE']='1';env['DOT_SAGE']=str(root/'sage-user')
start=time.monotonic();result=subprocess.run(command,cwd=root/package,env=env,text=True,capture_output=True,timeout=240)
name=package+'-'+program.removesuffix('.py')
(R/(name+'.stdout.txt')).write_text(result.stdout)
(R/(name+'.stderr.txt')).write_text(result.stderr)
record={'command':command,'cwd':str(root/package),'exit_code':result.returncode,'seconds':time.monotonic()-start,
        'stdout_sha256':hashlib.sha256(result.stdout.encode()).hexdigest(),
        'stderr_sha256':hashlib.sha256(result.stderr.encode()).hexdigest(),
        'entry_sha256':hashlib.sha256((root/package/program).read_bytes()).hexdigest(),
        'repository_pythonpath':False,'isolated_python_mode':True,'automatic_promotions':0}
(R/(name+'.run.json')).write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'name':name,'exit_code':result.returncode,'seconds':record['seconds'],'stdout_tail':result.stdout[-1600:],'stderr':result.stderr[-1000:]}))
raise SystemExit(result.returncode)
