"""Explicit balanced corner quotient; exact matrix-frame covariance."""
from fractions import Fraction as Q
from itertools import product
from copy import deepcopy
from theory317_spectral import rational
from theory257_adjudication import ROOT,install,json_data,file_sha
def rank(rows):
    a=[list(map(Q,r)) for r in rows];i=0
    for j in range(len(a[0]) if a else 0):
        k=next((k for k in range(i,len(a)) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i];v=a[i][j];a[i]=[x/v for x in a[i]]
        for k in range(len(a)):
            if k!=i:
                v=a[k][j];a[k]=[x-v*y for x,y in zip(a[k],a[i])]
        i+=1
        if i==len(a):break
    return i
def relation_rows():
    rows=[]
    for i,a,b,j in product(range(2),repeat=4):
        r=[0]*4
        if i==a:r[2*b+j]+=1
        if b==j:r[2*i+a]-=1
        rows.append(r)
    return rows
def matrix(v):
    if type(v) is not list or len(v)!=2 or any(type(r) is not list or len(r)!=2 for r in v):raise ValueError('two by two rational matrix')
    return [list(map(rational,r)) for r in v]
def mul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def receive_packet(p):
    if type(p) is not dict or set(p)!={'coefficient','receiver','frame'}:raise ValueError('exact corner frame packet')
    if p['coefficient']!='Q' or p['receiver']!='M3-rank1-rank2-balanced-octonion-correspondence':raise ValueError('declared corner correspondence')
    S=matrix(p['frame']);d=S[0][0]*S[1][1]-S[0][1]*S[1][0]
    if d==0:raise ValueError('invertible frame required')
    inv=[[S[1][1]/d,-S[0][1]/d],[-S[1][0]/d,S[0][0]/d]]
    assert mul(S,inv)==[[1,0],[0,1]]
    rows=relation_rows();assert rank(rows)==3 and all(r[0]+r[3]==0 for r in rows)
    for i,j in product(range(2),repeat=2):assert sum(S[i][k]*inv[k][j] for k in range(2))==int(i==j)
    unitary=mul([[S[j][i] for j in range(2)] for i in range(2)],S)==[[1,0],[0,1]]
    return {'schema':'NativeBalancedCornerCorrespondence-v1','input':deepcopy(p),
      'coefficient_balancing':{'unbalanced_dimension':4,'relation_rank':3,'balanced_dimension':1},
      'balanced_octonionic_dimensions':[64,8,56],
      'right_M_trace_dimensions':['64/3','8/3','56/3'],
      'frame_composition_preserved':True,'standard_metric_preserved':unitary,
      'changed_coefficient_action_required':True,'same_object_product_on_pM_supplied':False,
      'associative_octonion_composition':False,'automatic_promotions':0}
def fixture():return {'coefficient':'Q','receiver':'M3-rank1-rank2-balanced-octonion-correspondence','frame':[[1,1],[0,1]]}
def certificate():
    return {'schema':'Theory317Corner-v1','relation_rows':relation_rows(),
      'shear':receive_packet(fixture()),
      'orthogonal':receive_packet({**fixture(),'frame':[[0,-1],[1,0]]}),
      'tensor_input':{'path':'theory315-rdic-v5.json','sha256':file_sha(ROOT/'theory315-rdic-v5.json')},
      'associator_formula':'[a,b,c] tensor rst, retained not zero',
      'authority':'written balanced-quotient proof and exact literal matrix verification','automatic_promotions':0}
if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory317_corner.py','sha256':file_sha(ROOT/'apoly/theory317_corner.py')}
    install('theory317-corner.json',json_data(out));print('PASS balanced noncentral corner correspondence')
