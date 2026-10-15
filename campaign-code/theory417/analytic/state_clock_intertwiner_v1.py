"""Exact spectral obstruction for simultaneous original B81/PF-head clocks."""
from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent;B=matrix(QQ,json.load(open('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'))['bidomain_matrix'])
sp=importlib.util.spec_from_file_location('q416','campaign-code/theory416/analytic/quantum_haar_v1.py');q=importlib.util.module_from_spec(sp);sp.loader.exec_module(q);pi,G,_,_=q.head();K=G.base_ring()
P=PolynomialRing(K,'x');x=P.gen();f=P(B.charpoly());g=P(G.charpoly());h=f.gcd(g)
fb=f.factor();fg=g.factor();print('COMMON',h,'degree',h.degree(),flush=True)
assert h==x
# Distinct spectra away0 and diagonalizability force every intertwiner to factor through constants.
assert B==B.T and B.rank()==80 and G.rank()==80
assert all(sum(G[i,j]for j in range(81))==0 for i in range(81))
assert pi*G==0
# A unital intertwiner J from G functions to B functions has only J=1*pi.
J=matrix(K,81,lambda i,j:pi[j]);assert B.change_ring(K)*J==J*G and J*vector(K,[1]*81)==vector(K,[1]*81)
assert J.rank()==1
# The reverse unital intertwiner is the uniform mean, likewise rank1.
Jrev=matrix(K,81,lambda i,j:QQ(1)/81);assert G*Jrev==Jrev*B and Jrev.rank()==1
out={'schema':'Theory417ActualClockIntertwinerObstruction-v1','status':'PASS','actual_receivers':['original rational noncommuting Work2 B81','actual faithful40/41 PF-head G=(5/2)I-EA-(3/2)EB'],'coefficient_field':str(K),'B_characteristic_factors':[(str(p),int(e))for p,e in fb],'G_characteristic_factors':[(str(p),int(e))for p,e in fg],'characteristic_gcd':str(h),'B_rank':80,'G_rank':80,'conclusion':'Every linear J with B J=J G has rank<=1. If J is unital, J=1*pi, so every such unital clock intertwiner erases all nonconstant labels. Reverse direction similarly uses the uniform mean.','proof':'Both generators are diagonalizable in their reversible inner products. Spectral gcd=x means an intertwiner can only connect the one-dimensional0-eigenspaces. The left nullvector ofG ispi.','information_preserving_intertwiner_exists':False,'exact_reset_map_is_positive_state_preserving':True,'reopening':['allow time rescaling and recompute spectral overlap','change generator or state explicitly','nonlinear/non-clock comparison with declared information loss','original physical clock is a different missing map'],'nonclaims':['no arbitrary abstract relationship','no obstruction to every cable action','no state-preserving information map without clock intertwining'],'automatic_promotions':0,'native_composable':False}
(D/'state-clock-intertwiner-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
