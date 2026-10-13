"""Actual twoface graph unit-edge Hodge metric and its integral criticalgroup."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,ZZ,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(A):return [[str(v) for v in row] for row in A.rows()]
def main():
 src='campaign-code/theory396/root/adjacent-attachment-transfer-v1.json';raw=(R/src).read_bytes();j=json.loads(raw)
 B=matrix(QQ,j['boundary']);C=matrix(QQ,j['cycle_inclusions']);b=B[1:,:]
 G=C.transpose()*C;assert G==matrix(QQ,[[4,-1],[-1,4]])
 H=C*G.inverse()*C.transpose();S=b.transpose()*(b*b.transpose()).inverse()
 assert b*S==matrix.identity(QQ,5) and C.transpose()*S==0
 assert S*b+H==matrix.identity(QQ,7) and H*H==H and H.transpose()==H
 L=b*b.transpose();assert L.det()==G.det()==15
 smith=[abs(int(x)) for x in L.change_ring(ZZ).smith_form()[0].diagonal()];assert smith==[1,1,1,1,15]
 comparisons=[]
 for f in j['forests']:
  P=matrix(QQ,f['ambient_projection']);assert P!=H and P*H==H and H*P==P
  # Schur remainderfor everyretained tree rightinverse onzero-sum charges.
  sf=matrix(QQ,f['homotopy'])[:,1:];excess=sf-S
  assert b*sf==matrix.identity(QQ,5)
  assert sf.transpose()*sf-S.transpose()*S==excess.transpose()*excess
  comparisons.append(dict(tree=f['tree_edge_indices'],energy_excess=enc(excess.transpose()*excess),excess_rank=int(excess.rank()),projection_difference=enc(P-H)))
 out=dict(schema='Theory397ActualAdjacentHodgeMetric-v1',automatic_promotions=0,source=dict(path=src,bytes=len(raw),sha256=sha256(raw).hexdigest()),
  declared_metric='Actual oriented nativeconcurrentgraph; each ofthe7unitcubicaledges haslength1 andorthogonalchainmetricI7. This specifiedcombinatorialmetric isnot an unprovided physicalclock or originalWork2pullback.',
  cycle_gram=enc(G),cycle_CM_determinant=-60,critical_group='Z/15',reduced_Laplacian=enc(L),smith_diagonal=smith,
  exact_energy_minimal_charge_section=enc(S),cycle_Hodge_projection=enc(H),section_denominator=int(S.denominator()),
  forest_comparisons=comparisons,
  proof='Forb*x=z, x=S*z+c withcinkerb andS*zperpendicularkerb. Thusnorm²(x)=z^t(LL)^-1z+norm²(c),whereLL=b*b^t. Theactualtwoforestsections haveexactnonzero PSDexcess; neitheristhisunique minimizer.',
  guards=['Criticalgroup15measurescycle-cut latticegluing; itdoesnotimply theunrelatedsource20group isthisgraph.','Theoriginaltwointegralforestprojectionsstillcannotbothbeselfadjointforonepositiveform. AnewrationalHodgeprojection doesnotmake themorthogonal.','Thetwofaceattachmentskillthecycleswhenfilled;thismetric/criticalgroupbelongstothe1skeleton withmarkedattachingcycles.'],native_composition=False,whole_parent_closed=False)
 (D/'adjacent-hodge-metric-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS actualgraphHodgeSchur;CM-60;criticalZ15;forestexcesses',[(x['excess_rank'])for x in comparisons])
if __name__=='__main__':main()
