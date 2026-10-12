from pathlib import Path
import gzip,json,sys,importlib.util,time
P=Path(__file__).parent
sp=importlib.util.spec_from_file_location('blocks',P/'cm11_blocks_v1.py');M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
kind=sys.argv[1];d=json.loads(gzip.decompress((P/(kind+'-matrix-v1.json.gz')).read_bytes()));T=[{}for _ in range(d['shape'][1])]
for i,row in enumerate(d['rows']):
 for j,v in row:T[j][i]=v
start=time.time();c,r,ok=M.reduce(T,900);M.dump(kind+'-transpose-certificate-v1.json.gz',dict(certificate=c,residual_rows=[sorted(x.items())for x in r],finished=ok,matrix_orientation='transpose'))
M.dump(kind+'-transpose-result-v1.json',dict(block=kind,shape=d['shape'],finished=ok,smith=[abs(x['pivot'])for x in c],elapsed_seconds=time.time()-start,automatic_promotions=0));print('DONE',kind,ok,len(c),flush=True)
