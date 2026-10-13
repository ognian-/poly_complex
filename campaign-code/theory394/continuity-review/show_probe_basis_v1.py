import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'root'))
from gasket_perturbation_service_v1 import execute
from sage.all import QQ,matrix,vector
z=execute(dict(schema='Theory394GasketPerturbationInput-v1',alpha='2/3',beta='-3/5',receiver='declared-rational-perturbation-of-six-cell-gasket'))
B=matrix(QQ,z['actual_original_boundary']);P=matrix(QQ,z['oblique_chain_projector']);h0=vector(QQ,[1,1,1,0,0,0]);h1=vector(QQ,[0,0,0,1,-1,1]);v1=vector(QQ,[0,0,0,1,1,0]);v2=vector(QQ,[0,0,0,1,-1,-2]);U=matrix(QQ,[h0,h1,B*v1,v1,B*v2,v2]).transpose()
print('P',U.inverse()*P*U);print('B',U.inverse()*B*U);print('Gram',U.transpose()*U)
