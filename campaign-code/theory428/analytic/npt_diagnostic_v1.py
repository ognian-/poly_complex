from sage.all import *
from pathlib import Path
p=Path('campaign-code/theory428/analytic/npt_boundary_v1.py');s=p.read_text().split('P=PolynomialRing(AA')[0];ns={'__file__':'campaign-code/theory428/analytic/npt_diagnostic_v1.py'};exec(compile(s,str(p),'exec'),ns)
print('PREFIX_DONE',flush=True)
for r in range(2):
 C=ns['corner'](ns['state'],r);D=ns['corner'](ns['direction'],r);print('CORNER',r,[x.minpoly().degree()for x in C.list()],flush=True)
 P=PolynomialRing(AA,'h');h=P.gen();f=(C.change_ring(P)+h*D.change_ring(P)).det();print('POLY',r,[x.minpoly().degree()for x in f.list()],flush=True)
