from sage.all import *
from pathlib import Path
from itertools import combinations
import json,hashlib,datetime
D=Path(__file__).parent
source=Path('../poly-assist/sources/arxiv/2609.30236v1/source/cupresnew.tex');b=source.read_bytes();(D/'as3-source-addendum-v1.json').write_text(json.dumps(dict(source=dict(path=str(source),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)),read_window=[1,110],frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),mechanism='Functorial propercrystalline/MonskyWashnitzer comparison; actual quotientnorm is independently reconstructed using divisors before code.',automatic_promotions=0),indent=2)+'\n')
z=json.load(open('campaign-code/theory419/integral-history/as3-deck-v1.json'));T=matrix(Zmod(9),z['rows'][-1]['deck_mod9']);T3=T.change_ring(GF(3));I=identity_matrix(Zmod(9),6)
selected=None
for js in combinations(range(6),3):
 cols=[]
 for j in js:u=I.column(j);cols.extend([u,T*u])
 B=matrix(Zmod(9),cols).T
 if B.det().is_unit():selected=js;break
assert selected is not None
C=block_diagonal_matrix([matrix(Zmod(9),[[0,-1],[1,-1]])]*3);assert T*B==B*C
pi=T-I;assert(pi**2+3*pi+3*I)==0
r=matrix(ZZ,[[int(a)for a in row]for row in pi]);S=r.augment(9*identity_matrix(ZZ,6)).smith_form()[0];invs=[int(abs(S[i,i]))for i in range(6)];assert invs==[1,1,1,3,3,3]
out=dict(schema='Theory420AS3WholeIntegralCyclotomic-v1',status='WRITTEN-ALL-Z3-NORM-WITH-EXACT-MARKED-BASIS-MOD9',automatic_promotions=0,receiver='H1_cris of smoothproperAS3 specialfiber v³-v=y⁴-y² overF3, originalsixformlattice andactualdecktranslation.',norm_proof='q:C→P1_y is theactualdegree3Galoisquotient. OnDiv0(C),q* q_*D=(1+sigma+sigma²)D, includingramification multiplicities. OnPic0 thisfactors throughJac(P1)=0, so1+sigma+sigma²=0 asactualJac(C)endomorphism. FunctorialH1_cris thereforehasexactnormzero overZ3, notonlymod9. sigmais specialfiberautomorphism; no propercharacteristiczero lift asserted.',integral_structure='O=Z3[zeta3],uniformizerpi=zeta3-1,pi²+3pi+3=0, isDVR. H1cris freeZ3rank6 andtorsionfreeO because nonzeroOelements invert aftertensorQ3. Therefore itisfreeO rank3. Kernel(sigma-I)=0 andcoinvariantsO³/pi=(F3)³.',selected_original_form_indices=list(selected),O_basis_mod9=[[int(a)for a in row]for row in B],det_mod9=int(B.det()),cyclotomic_blocks=[[int(a)for a in row]for row in C],coinvariant_Smith_mod9=invs,exact_basis_lift_reason='Selectedoriginalintegralforms andtheiractualdecktranslates give abasis mod3; Nakayama lifts toZ3basis. O-generatorsarethethreeoriginalforms. Thefullmatrixentries remainunspecified buttheintegralmoduleisdetermined.',target_guard='Any maptofreeZ3targetwithtrivialdeck action vanishesintegrally: X(T-I)=0 implies3X=0 fromnorm, soX=0. NontrivialtargetOaction mustbesupplied fromactualgeometry; anabstractrank-compatible matrix isnotthatproducer.',remaining='Actual originalHermitian/coefficientmap, targetgeometricdeckaction, originalA5/J7comparison,pairingunderO, positiveWittdifferential/PD/Nygaard/solid maps remain; nofixedgaugefullZ3Fmatrixclaimed.')
(D/'as3-integral-cyclotomic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS integralAS3 O³, basis',selected,'mod9det',B.det())
