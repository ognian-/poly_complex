"""Additional runtime and bounded-language controls for the independent review."""
from sage.all import *
from pathlib import Path
import json,gzip,shutil,subprocess,hashlib
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent;G=ROOT/'campaign-code/theory431/geometry'
# Isolated filesystem fixture: never mutate the original sealed input.
fixture=D/'isolated-tamper-fixture';script=fixture/'campaign-code/theory431/geometry/theta_descent_service_v1.py';script.parent.mkdir(parents=True,exist_ok=True)
shutil.copyfile(G/'theta_descent_service_v1.py',script)
manifest=json.loads((G/'theta-service-dependencies-v1.json').read_text());(script.parent/'theta-service-dependencies-v1.json').write_text(json.dumps(manifest)+'\n')
for p in manifest:
    dst=fixture/p;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/p,dst)
mutated=fixture/'campaign-code/theory431/geometry/theta-actual-descent-output-v1.json';mutated.write_bytes(mutated.read_bytes()+b'\n')
request=D/'theta-n3-request-v1.json';proc=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(script),str(request)],cwd=ROOT,capture_output=True,text=True);result=json.loads(proc.stdout)
assert proc.returncode==2 and result['status']=='REJECTED' and 'changed pinned dependency' in result['reason']
(D/'isolated-dependency-hostile-cli-v1.json').write_text(proc.stdout)
# Thirteen exponent variables. Every branch-point valuation supplies 2a_j+b+c=0.
C=matrix(ZZ,11,13,lambda i,j: 2 if i==j else 1 if j in [11,12] else 0)
assert C.rank()==11 and C.right_kernel().rank()==2
ker=C.right_kernel_matrix();assert all(len(set(row[:11]))==1 and row[11]+row[12]==-2*row[0] for row in ker)
P=PolynomialRing(QQ,['A','B']);A,B=P.gens();F=P.fraction_field()
for a,b in [(2,3),(-3,7),(0,-2)]:
    c=-2*a-b;r=a+b;assert F((A*B)**a*A**b*B**c)==F((A/B)**r)
# Exact source archive arithmetic, without rerunning the 497-second component calculation.
with gzip.open(G/'mixed-all-component-bounds-v1.jsonl.gz','rt') as f: rows=[json.loads(line) for line in f]
assert len(rows)==128 and len({r['component'] for r in rows})==128
assert sum(r['columns'] for r in rows)==151552 and sum(r['rank_lower_bound'] for r in rows)==128056 and sum(r['kernel_upper_bound'] for r in rows)==23496
assert all(r['prime']==103 and r['columns']-r['rank_lower_bound']==r['kernel_upper_bound'] and len(r['column_labels'])==r['columns'] for r in rows)
out={'schema':'Theory431IndependentGeometryAdditional-v1','status':'PASS','isolated_dependency_mutation_rejected':result,'original_inputs_mutated':False,'CM11_graph_exponent_constraint_rank':11,'CM11_remaining_exponent_dimension':2,'CM11_conclusion':'All branch constraints force g=c0*f^r; tame symbol1 forces c0=(-1)^r, hence {f,g}=r{f,-f}=0. This is only the fixed-first-entry graph-unit language.','mixed_archive_components':128,'mixed_archive_counts_consistent':True,'mixed_full_matrix_independently_rerun':False,'automatic_promotions':0}
(D/'additional-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS additional controls')
