from sage.all import *
from pathlib import Path
import json,gzip,time
P=Path(__file__).parent;start=time.time();a=json.load(gzip.open(P/'A2-42-matrix-v1.json.gz','rt'));c=json.load(gzip.open(P/'A2-42-coordinate-split-v1.json.gz','rt'));nr,nc=a['shape'];A=matrix(ZZ,nr,nc,{(i,j):v for i,row in enumerate(a['rows'])for j,v in row},sparse=True);W=matrix(ZZ,c['right_inverse']);M=A.matrix_from_rows(c['selected_rows']);C=A*W
assert M*W==identity_matrix(ZZ,170) and C*M==A
out=dict(independent_integer_reconstruction=True,all9450rows_reconstructed=True,coordinate_right_inverse=True,rank=170,saturated=True,elapsed_seconds=time.time()-start,automatic_promotions=0);(P/'A2-42-independent-replay-v1.json').write_text(json.dumps(out,indent=2));print('PASS',out)
