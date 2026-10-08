from pathlib import Path
import hashlib,json,sys
ROOT=Path('/home/ogi-agent/github/poly_complex');sys.path[:0]=[str(ROOT/'apoly'),str(ROOT)]
import theory356_computation as subject
# Independent pure-E tuple constructors, matching the reviewed mathematical
# macro definitions, without invoking the old Python macro constructors.
one=('one',)
def E(a,b):return ('E',a,b)
def X(a):return E(a,one)
def L(a):return E(one,X(E(one,a)))
def S(a,b):return E(L(a),X(b))
def G(a):return S(X(a),a)
def N(a):return S(G(a),X(a))
def A(a,b):return S(X(a),S(G(a),b))
def P(a,b):return X(A(L(a),L(b)))
def M(a,b):
    ex,ey,gx,gy=X(a),X(b),G(a),G(b)
    return S(A(P(ex,ey),P(gx,gy)),A(P(ex,gy),P(gx,ey)))
def R(a):return X(N(L(a)))
two=A(one,one);four=A(two,two);five=A(four,one)
roots=[A(M(five,('variable','X')),N(one)),('variable','Y'),M(A(('variable','t'),one),R(five))]
nodes=[];terms={};memo={}
def linearize(t):
    if id(t) in memo:return memo[id(t)]
    key=('E',linearize(t[1]),linearize(t[2])) if t[0]=='E' else t
    if key not in terms:terms[key]=len(nodes);nodes.append(list(key))
    memo[id(t)]=terms[key]
    return memo[id(t)]
outputs=[linearize(t)for t in roots]
actual=subject.eml_receipt()
assert actual['dag']['nodes']==nodes and actual['dag']['outputs']==outputs
assert actual['raw_gate_by_gate_jet_execution_completed'] is False
p=subject.fixture('eml-affine-jet');p['tail']=['0','0','0'];out=subject.construct(p)
assert out['eml']['fixed_affine_probe_point']==['3/10','1/2','1/2']
assert out['branch_target_coordinates']==['0','0','1/5']
report={'authority':'literal native tuple-DAG correspondence check plus separately reviewed formal global domains/evaluation; advisory only',
'automatic_promotions':0,'module_sha256':hashlib.sha256((ROOT/'apoly/theory356_computation.py').read_bytes()).hexdigest(),
'formal_kernel_sha256':hashlib.sha256((ROOT/'env-lean/EnvLean/Theory356.lean').read_bytes()).hexdigest(),
'native_current_dag_nodes':len(nodes),'native_current_E_nodes':sum(n[0]=='E' for n in nodes),
'native_current_dag_sha256':actual['dag_sha256'],'native_tuple_correspondence':True,'raw_gate_by_gate_jet_execution_completed':False}
Path('/tmp/theory356-computation-skeptic/current-eml-check.json').write_text(json.dumps(report,indent=2)+'\n')
Path('/tmp/theory356-computation-skeptic/current-dag.json').write_text(json.dumps(actual['dag'],indent=2)+'\n')
print(json.dumps(report,indent=2))
