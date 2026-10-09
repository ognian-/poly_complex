"""Actual half-line recorder on all local cylinders and arbitrary full tails."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict
import json
OUT=Path(__file__).resolve().parent
# cell=(work,mark,history), all literal alphabets and every3-cell neighborhood.
A=(0,1);H=('perp','#','i0','i1');CELLS=tuple(product(A,(0,1),H));NUM={c:i for i,c in enumerate(CELLS)}
B=3*len(CELLS)+1;CONTROLS=('Rq','Rh','Bq','Bh','Ti0','Ti1','Si0','Si1')
INSTRUCTIONS={'i0':dict(q='q',a=0,outq='q',write=1,e=1),'i1':dict(q='q',a=1,outq='h',write=0,e=-1)}
def step(control,window):
 left,current,right=window;c,m,k=current;w=list(window)
 if control=='Rq' and m==0:
  i='i'+str(c);d=INSTRUCTIONS[i];w[1]=(d['write'],0,k);return 'T'+i,d['e'],tuple(w),'work'
 if control.startswith('T') and m==0 and k!='perp':w[1]=(c,1,k);return 'S'+control[1:],1,tuple(w),'mark'
 if control.startswith('S') and m==0:
  if k!='perp':return control,1,tuple(w),'scan'
  if right[2]=='perp':
   i=control[1:];w[1]=(c,0,i);return 'B'+INSTRUCTIONS[i]['outq'],0,tuple(w),'append'
 if control.startswith('B') and k!='perp':
  if m==0:return control,-1,tuple(w),'return'
  if m==1:w[1]=(c,0,k);return 'R'+control[1:],0,tuple(w),'erase'
 return None

def code(prefix):return sum(Q(1+3*NUM[c],B**(r+1)) for r,c in enumerate(prefix))
def branch(control,window):
 s=step(control,window)
 if s is None:return None
 out,e,w,row=s
 srcleft=(window[0],);srcright=(window[1],window[2])
 tgtleft=tuple(w[j+1] for j in range(e-1,-2,-1));tgtright=tuple(w[j+1] for j in range(e,2))
 x=code(srcleft);y=code(srcright);xp=code(tgtleft);yp=code(tgtright);sx=Q(B)**(-e);sy=Q(B)**e
 return dict(control=control,input=[list(c) for c in window],row=row,target_control=out,e=e,source_left=list(map(list,srcleft)),source_right=list(map(list,srcright)),target_left=list(map(list,tgtleft)),target_right=list(map(list,tgtright)),linear=[str(sx),str(sy)],translation=[str(xp-sx*x),str(yp-sy*y)],inverse_linear=[str(1/sx),str(1/sy)],determinant=str(sx*sy),Hessian='zero on literal full branch',image_full_tail_cylinder=True)

def prefixes(row):return tuple(map(tuple,row['target_left'])),tuple(map(tuple,row['target_right']))
def compatible(a,b):return a[:min(len(a),len(b))]==b[:min(len(a),len(b))]
def inverse_descriptor(target,left,right):
 # Full inverse reads output coordinates that identify the original row.
 def cell(offset):return left[-offset-1] if offset<0 else right[offset]
 if target.startswith('T'):
  i=target[1:];d=INSTRUCTIONS[i];return dict(row='work',old_control='Rq',e=d['e'],restored_work=d['a'])
 if target.startswith('S'):
  return dict(row='mark' if cell(-1)[1]==1 else 'scan',old_control='T'+target[1:] if cell(-1)[1]==1 else target,e=1)
 if target.startswith('B'):
  if cell(1)[2]=='perp':
   i=cell(0)[2]
   if i not in INSTRUCTIONS or target!='B'+INSTRUCTIONS[i]['outq']:return None
   return dict(row='append',old_control='S'+i,e=0)
  return dict(row='return',old_control=target,e=-1)
 if target.startswith('R'):return dict(row='erase',old_control='B'+target[1:],e=0)
 return None

if __name__=='__main__':
 branches=[r for ctl in CONTROLS for w in product(CELLS,repeat=3) if (r:=branch(ctl,w))]
 by=defaultdict(list)
 for r in branches:by[r['target_control']].append(r)
 collisions=[];inverse_checks=0
 # Exact compatibility index grouped by length; output cylinders retain3cells.
 # Coarsen each already-seen prefix pair to every shorter length, avoiding tails.
 index={};coarse=defaultdict(list);compatibility_checks=0
 for k,r in enumerate(branches):
  le,ri=prefixes(r);target=r['target_control'];key=(target,len(le),len(ri),le,ri)
  for llen in range(4):
   for rlen in range(4):
    # alloutput length pairs sum3; only those can occur.
    if llen+rlen!=3:continue
    if llen<=len(le) and rlen<=len(ri):
     old=index.get((target,llen,rlen,le[:llen],ri[:rlen]))
     if old is not None:collisions.append([old,k])
    elif llen>=len(le) and rlen>=len(ri):
     collisions.extend([[old,k] for old in coarse.get((target,llen,rlen,len(le),len(ri),le,ri),[])])
    else:
     # Trade one knowncell between tracks; lookup by shared prefix lengths.
     oldids=coarse.get((target,llen,rlen,min(llen,len(le)),min(rlen,len(ri)),le[:min(llen,len(le))],ri[:min(rlen,len(ri))]),[])
     for old in oldids:
      lo,ro=prefixes(branches[old]);compatibility_checks+=1
      if compatible(le,lo) and compatible(ri,ro):collisions.append([old,k])
  index[key]=k
  for aa in range(len(le)+1):
   for bb in range(len(ri)+1):coarse[(target,len(le),len(ri),aa,bb,le[:aa],ri[:bb])].append(k)
  for filler in [CELLS[0],CELLS[-1]]:
   lo=le+(filler,)*(3-len(le));ro=ri+(filler,)*(3-len(ri));inv=inverse_descriptor(r['target_control'],lo,ro)
   assert inv is not None and inv['row']==r['row'] and inv['old_control']==r['control'] and inv['e']==r['e']
   # Recover the entire old3cell window, using the output neighbor inverse.
   def ocell(j):return lo[-j-1] if j<0 else ro[j]
   oldwin=[ocell(j-inv['e']) for j in [-1,0,1]]
   wc,mc,hc=oldwin[1]
   if inv['row']=='work':oldwin[1]=(inv['restored_work'],mc,hc)
   elif inv['row']=='mark':oldwin[1]=(wc,0,hc)
   elif inv['row']=='append':oldwin[1]=(wc,mc,'perp')
   elif inv['row']=='erase':oldwin[1]=(wc,1,hc)
   assert oldwin==list(map(tuple,r['input']))
   inverse_checks+=1
 assert not collisions
 # All-tail coding formula exact, use independently chosen rational tails.
 tail_checks=[]
 for r in branches[::max(1,len(branches)//50)]:
  e=r['e'];sx,sy=map(Q,r['linear']);tx,ty=map(Q,r['translation']);srcle=tuple(map(tuple,r['source_left']));srcri=tuple(map(tuple,r['source_right']));tle,tri=prefixes(r)
  for u,v in [(Q(1,7),Q(2,9)),(Q(5,13),Q(7,17))]:
   x=code(srcle)+u/Q(B);y=code(srcri)+v/Q(B**2)
   xp=code(tle)+u/Q(B**len(tle));yp=code(tri)+v/Q(B**len(tri))
   assert sx*x+tx==xp and sy*y+ty==yp
   assert (xp-tx)/sx==x and (yp-ty)/sy==y
   tail_checks.append(dict(branch_control=r['control'],row=r['row'],e=e,left_tail=str(u),right_tail=str(v)))
 # Full tail separation bound and nonlinear primitive hostile.
 precision=[dict(n=n,code_gap=str(Q(2,B**n)),alltime_uniform_positive_gap=False) for n in [1,2,5,20,100]]
 summary=dict(schema='Theory363FilledHalflineAllTailRecorder-v1',automatic_promotions=0,source='actual guarded-history half-line table510-578 and compilers guarded-window288-307',instructions=INSTRUCTIONS,alphabet=[list(c) for c in CELLS],controls=CONTROLS,base=B,branch_count=len(branches),full_window='literal work×mark×history at offsets-1,0,+1',all_finite_window_inputs=len(CONTROLS)*len(CELLS)**3,output_prefix_compatibility_collision_count=len(collisions),output_prefix_index_size=len(index),compatibility_comparisons=compatibility_checks,exact_inverse_checks=inverse_checks,arbitrary_tail_affine_checks=tail_checks,precision=precision,jet=dict(branch_Jacobian='diag(B^-e,B^e)',branch_Hessian='zero',full_inverse='diag(B^e,B^-e)',nonlinear_sinh_hostile='sinh has derivativecosh and secondderivativesinh; at0 thirdderivative1 whereas affine branch thirdderivative0'),no_alltime_uniform_precision=True,whole_box_solenoidal_realization=False,source376_lean_formal_scope_imported=False)
 (OUT/'halfline-full-branches-v1.json').write_text(json.dumps(branches,indent=2)+'\n')
 (OUT/'halfline-alltail-receipt-v1.json').write_text(json.dumps(summary,indent=2)+'\n')
 print('branches',len(branches),'fullinputs',summary['all_finite_window_inputs'],'inversechecks',inverse_checks,'outputprefixes',len(index),'collisions',len(collisions),'tailchecks',len(tail_checks),flush=True)
