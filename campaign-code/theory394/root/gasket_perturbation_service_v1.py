"""Finite source perturbation on the actual gasket's declared changed boundary."""
from pathlib import Path
import json,re,sys
from sage.all import QQ,matrix,vector
R=Path(__file__).resolve().parents[3]
INPUT_SORT='Theory394GasketPerturbationInput';OUTPUT_SORT='Theory394GasketPerturbationWitness'
def need(x,why):
 if not x:raise ValueError(why)
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def rational(s):
 need(type(s)is str and len(s)<80 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',s),'exact bounded rational string required');return QQ(s)
def execute(z):
 need(type(z)is dict and set(z)=={'schema','alpha','beta','receiver'},'exact four fields')
 need(z['schema']==INPUT_SORT+'-v1'and z['receiver']=='declared-rational-perturbation-of-six-cell-gasket','schema and changed-boundary receiver must be explicit')
 a,b=rational(z['alpha']),rational(z['beta']);old=json.loads((R/'campaign-code/theory391/root/experiments/positive-c-input-v1.json').read_bytes());B=matrix(QQ,old['boundary']);I=matrix.identity(QQ,6)
 v=vector(QQ,[0,0,0,1,1,0]);v2=vector(QQ,[0,0,0,1,-1,-2]);u=B*v;u2=B*v2;hc=vector(QQ,[0,0,0,1,-1,1]);hc0=vector(QQ,[1,1,1,0,0,0]);Y=matrix(QQ,[hc0,hc,u2,v2]).transpose();p=(Y.transpose()*Y).inverse()*Y.transpose();h=v.column()*u.row()/(u*u)
 need(p*Y==matrix.identity(QQ,4)and B*h+h*B==I-Y*p and h*h==0 and p*h==0 and h*Y==0,'actual initial strong retract')
 delta=a*u.column()*hc.row()/(hc*hc)+b*u2.column()*v.row()/(v*v);D=B+delta;need(D*D==0 and (h*delta)**2==0 and (delta*h)**2==0,'exact finite nilpotence and chain guards')
 ih=(I-h*delta)*Y;ph=p*(I-delta*h);hh=h*(I-delta*h);dd=p*B*Y+p*delta*(I-h*delta)*Y;P=ih*ph
 need(ph*ih==matrix.identity(QQ,4)and D*ih==ih*dd and ph*D==dd*ph and D*hh+hh*D==I-P and dd*dd==0,'all perturbed SDR identities')
 orth=ih*(ih.transpose()*ih).inverse()*ih.transpose();defect=D*orth-orth*D
 cycle=hc-a*v+a*b*v2;need(D*cycle==0,'transported actual cycle')
 # Complete split basis supplies a positive form in which the actual oblique
 # retract is orthogonal; the metric and associated volume law change.
 ker=ph.right_kernel().basis_matrix().transpose();U=ih.augment(ker);Ui=U.inverse();H=Ui.transpose()*Ui;need(P.transpose()*H==H*P,'positive split-metric adjoint guard')
 return dict(schema=OUTPUT_SORT+'-v1',automatic_promotions=0,native_composable=False,authority='separately-callable-exact-finite-source-checker',alpha=str(a),beta=str(b),actual_original_boundary=enc(B),declared_perturbation=enc(delta),changed_boundary=enc(D),initial_inclusion=enc(Y),initial_projection=enc(p),initial_homotopy=enc(h),perturbed_inclusion=enc(ih),perturbed_projection=enc(ph),perturbed_homotopy=enc(hh),effective_differential=enc(dd),second_order_effective_entry=str(dd[2,1]),expected_second_order_entry=str(-a*b),retained_cycle=list(map(str,cycle)),original_cycle_is_still_closed=not bool(D*hc),oblique_chain_projector=enc(P),oblique_symmetry_defect_rank=int((P-P.transpose()).rank()),Euclidean_image_projection=enc(orth),Euclidean_chain_commutator_rank=int(defect.rank()),positive_split_metric=enc(H),guards=['The actual cell vector space has a declared rational changed differential; this is not an unprovided original RDIC attachment.','Only the finite linear perturbation mechanism is instantiated; geometricG4/G5 locality/cyclicity and continuum tensor assumptions are not inferred.','An oblique cochain retract is not a Euclidean orthogonal DPP kernel. Replacing it by the orthogonal image projector must retain the displayed commutator.','The supplied split metric restores self-adjointness of the retract but changes the metric/volume receiver; no literal-coordinate conditioning equivalence.'])
def unique(pairs):
 d={}
 for k,v in pairs:need(k not in d,'duplicate JSON key');d[k]=v
 return d
if __name__=='__main__':
 try:print(json.dumps(execute(json.load(sys.stdin,object_pairs_hook=unique)),sort_keys=True))
 except (ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));sys.exit(2)
