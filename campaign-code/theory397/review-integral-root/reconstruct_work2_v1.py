"""Independent receiver-local Work2 KKT, competitor and next-wall checks."""
from pathlib import Path
import json,gzip,hashlib
from sage.all import QQ,ZZ,PolynomialRing,matrix,vector,ceil,floor
from sage.numerical.mip import MixedIntegerLinearProgram
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def load(p):
 p=R/p
 return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def main():
 paths=['campaign-code/theory397/integral-history/work2-next-wall-v1.json','campaign-code/theory397/integral-history/work2-independent-phase-v1.json','campaign-code/theory393/root/experiments/double-periodic-cup-v1.json','campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz','campaign-code/theory396/integral-history/work2-postwall-release-v1.json']
 j,off,marks,prev,primary,glob,released=[load(p) for p in paths]
 A=matrix(QQ,marks['full_marked_comparison']['columns']).transpose()
 rowix=list(A.transpose().pivots());Ar=A.matrix_from_rows(rowix)
 assert A.dimensions()==(85,324) and len(rowix)==84
 w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
 P=PolynomialRing(QQ,'t');t=P.gen();Rpol=P(j['radius']);x=vector(P,[P(s) for s in j['full324']]);u=vector(P,[x[i]/w[i] for i in range(324)])
 lo,hi=map(QQ,j['global_interval']);win=prev['all_secondary_results'][prev['winner_indices'][0]];n=vector(QQ,win['integer_periods']);p=A*x+n
 active=[tuple(z) for z in released['results'][0]['active']];ai={i for i,s in active};free=[i for i in range(324) if i not in ai]
 for end,l in zip((lo,hi),j['endpoint_multipliers']):
  uu=vector(QQ,[z(end) for z in u]);lam=vector(QQ,l);grad=2*uu+B.transpose()*lam
  assert max(abs(z) for z in uu)<=Rpol(end)<QQ(1)/18
  assert all(uu[i]==s*Rpol(end) and s*grad[i]<=0 for i,s in active)
  assert all(grad[i]==0 for i in free)
 y=vector(QQ,j['phase_polyhedron']['primary_dual'])
 assert sum(abs(v)*a for v,a in zip(y*A,w))==1
 assert y*(p-n)==Rpol
 # Explicitly close the primary/secondary lexicographic gap: this SAME dual
 # certifies radius >= R in every one of the 81 energy competitors.
 common={y*vector(QQ,r['integer_periods']) for r in prev['all_secondary_results']}
 assert common=={y*n}=={QQ(-5)/49}
 E=u*u;dp=vector(QQ,[q[1] for q in p]);energy_min=[]
 for b in prev['all_secondary_results']:
  if b['index']==win['index']:continue
  uv=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);gr=2*uv+B.transpose()*lm
  mus=[-sg*gr[i] for i,sg in b['active_bounds']];assert all(v>=0 for v in mus)
  # An exact supporting quadratic lower bound from the old KKT multiplier.
  lower=P(QQ(b['energy']))-(t-1170)*(sum(lm[k]*dp[i] for k,i in enumerate(rowix))+sum(mus)*Rpol[1])
  gap=lower-E;assert gap[2]<=0 and gap(lo)>0 and gap(hi)>0
  old=next(c for c in j['all80_energy_gaps'] if c['index']==b['index']);assert gap==P(old['gap'])
  energy_min.append(min(gap(lo),gap(hi)))
 assert len(energy_min)==80
 exclusions=[]
 for b in j['all162_exclusions']:
  yy=vector(QQ,b['dual']);assert sum(abs(v)*a for v,a in zip(yy*A,w))<=1
  gap=yy*(p-vector(QQ,b['integer_periods']))-Rpol
  assert gap==P(b['gap']) and min(gap(lo),gap(hi))>0
  exclusions.append(tuple(b['integer_periods']))
 assert len(exclusions)==len(set(exclusions))==162
 alln={tuple(b['integer_periods']) for b in prev['all_secondary_results']}|set(exclusions)
 assert alln=={tuple(b['integer_periods']) for b in glob['all_sector_lower_bound_cover']} and len(alln)==243
 bounds=[sum(abs(A[i,j])*w[j] for j in range(324))/18 for i in range(85)]
 for i,box in enumerate(glob['integer_boxes']):
  assert set(range(ceil(min(p[i](lo),p[i](hi))-bounds[i]),floor(max(p[i](lo),p[i](hi))+bounds[i])+1))<=set(box)
 print('PASS Work2 endpoint KKT, shared primary dual, 80+162 strict competitors, 243 boxes',flush=True)
 # Exact optimization over ALL equality multipliers; not the first zero of
 # one arbitrary multiplier interpolation.
 lp=MixedIntegerLinearProgram(maximization=True,solver='PPL');z=lp.new_variable(nonnegative=False);tau=z[84]
 lp.add_constraint(tau>=lo);lp.add_constraint(tau<=QQ(j['next_primal_boundary']))
 for i in free:lp.add_constraint(sum(B[k,i]*z[k] for k in range(84))==-2*(u[i][0]+u[i][1]*tau))
 for i,s in active:lp.add_constraint(s*(2*(u[i][0]+u[i][1]*tau)+sum(B[k,i]*z[k] for k in range(84)))<=0)
 lp.set_objective(tau);opt=QQ(lp.solve());assert opt==hi
 # The same 84-parameter map is a right inverse of the equality matrix.
 M=matrix(QQ,j['phase_polyhedron']['linear_minimizer_map']);C=matrix(QQ,j['phase_polyhedron']['compatibility_matrix'])
 assert B*M-matrix.identity(QQ,84)==C and C==0
 ph=off['phase'];xp=vector(QQ,ph['full324_minimizer']);pp=vector(QQ,ph['full85_periods']);rr=QQ(ph['radius']);up=vector(QQ,[xp[i]/w[i] for i in range(324)])
 assert A*xp==pp-n and max(abs(v) for v in up)<=rr<QQ(1)/18 and y*(pp-n)==rr
 grad=2*up+B.transpose()*vector(QQ,ph['multipliers'])
 assert all(grad[i]==0 for i in free) and all(s*grad[i]<=0 for i,s in active)
 oldp=vector(QQ,primary['periods']);oldR=QQ(primary['feasible_radius']);offenergy=[]
 for b in prev['all_secondary_results']:
  if b['index']==win['index']:continue
  uv=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);gr=2*uv+B.transpose()*lm
  mu=sum(-s*gr[i] for i,s in b['active_bounds'])
  gap=QQ(b['energy'])-sum(lm[k]*(pp[i]-oldp[i]) for k,i in enumerate(rowix))-mu*(rr-oldR)-up*up
  assert gap>0;offenergy.append(gap)
 assert offenergy==list(map(QQ,off['all80gaps']))
 offexc=[vector(QQ,b['dual'])*(pp-vector(QQ,b['integer_periods']))-rr for b in j['all162_exclusions']]
 assert offexc==list(map(QQ,off['all162gaps'])) and min(offexc)>0
 for i,box in enumerate(glob['integer_boxes']):assert set(range(ceil(pp[i]-bounds[i]),floor(pp[i]+bounds[i])+1))<=set(box)
 out=dict(schema='Theory397IndependentWork2Review-v1',status='PASS',inputs=[pin(p) for p in paths],common_primary_dual_pairing=str(y*n),all81_common_primary_lower_bound=True,all80_energy_bounds=True,all162_primary_exclusions=True,complete243_sector_cover=True,endpoint_KKT=True,exact_multiplier_polyhedron_optimum=str(opt),next_primal_boundary=j['next_primal_boundary'],all84_phase_map_equalities=True,changed_off_ray_global_certificate=True,automatic_promotions=0,
  interpretation='The rational next wall is the optimum over the full multiplier polyhedron for the fixed released-167 active branch. Continuation past that wall and arbitrary 84-phase global optimization remain open.')
 (D/'work2-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS exact dual wall and off-ray global certificate',flush=True)
if __name__=='__main__':main()
