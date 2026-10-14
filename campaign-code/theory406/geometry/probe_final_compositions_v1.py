import json,math,hashlib
from pathlib import Path
P=Path(__file__).parent
def read(n):return json.loads((P/n).read_text())
def put(n,x):(P/n).write_text(json.dumps(x,indent=2)+'\n')
a=read('Hermitian-decknorm-output-v1.json');b=read('Hermitian-deckN-output-v1.json')
assert a['half_trace_pairing']=='-6' and b['half_trace_pairing']=='18'
# B denotes the symmetric half-trace Rosati pairing, and n(f)=B(f,f).
npsi=(36+36+2*(-6))//4;bpsiN=(-6+18)//2
rows=[]
for k in [0,1,-1,2,-2]:
 n=npsi+60*k*k+2*k*bpsiN
 rows.append({'map':'phi*(1+sigma^2)+('+str(k)+')*N','coefficient_N':k,'delta7_killed':True,'Rosati_scalar':n,'gcd_scalar_10':math.gcd(n,10),'prime_to_10':math.gcd(n,10)==1})
assert npsi==15 and bpsiN==6 and rows[2]['Rosati_scalar']==63
put('Hermitian-prime10-retract-output-v1.json',{'schema':'Theory406HermitianPrime10Retract-v1','actual_field':'F729 with fixed inherited GF(3^6,a) model','notation':{'M':'q_* (M12 M23)_* p^*','N':'q_* (M12 M23 M12)_* p^*','phi':'unique actual M/2','sigma':'(x,y) -> (zeta7*x,y) on C7','D':'diag(g^(104*4),1,1) on H; p D = sigma^2 p','MD':'M composed with sigma^2; this is the first map in Hermitian-deckN-output-v1.json, whose literal_maps text abbreviates M imprecisely'},'inputs':['Hermitian-all2-output-v1.json','Hermitian-decknorm-output-v1.json','Hermitian-deckN-output-v1.json','campaign-code/theory405/geometry/Hermitian-torsion-output-v1.json'],'pairings':{'n_M':36,'n_N':60,'B_M_N':-6,'B_M_MD':-6,'B_MD_N':18,'n_psi':15,'B_psi_N':6},'rows':rows,'selected':{'eta':'phi*(1+sigma^2)-N','eta_delta7':0,'eta_eta_Rosati_adjoint':'[63] on E','prime_to_2_and_5':True,'surjective':True,'retract_coefficients':'After tensoring Hom with Z_(2) or Z_(5), (1/63)*eta_adjoint is a section of eta.'},'hostile_control':'psi kills delta7 and has odd norm15, but 5 divides15, so oddness alone does not yield prime-to10. phi itself has norm9 but does not kill delta7.','remaining':['Full integral/quaternionic Hom lattice','Exact degree and polarization of selected three-factor isogeny','F3 descent','Original degree-one NS/curve/state construction'], 'authority':'Exact changed finite geometry plus written Rosati composition; fresh independent review required.','automatic_promotions':0})
cy=[];j=1
for i in range(5):cy.append(j);k=3*j%11;j=min(k,11-k)
assert cy==[1,3,2,5,4] and j==1
put('CM11-descent-output-v1.json',{'schema':'Theory406CM11TwoPrimaryDescent-v1','cycle':'D=sum(i=1..5) Q(1-zeta11^i)-11[C], Q(a)=a_*[C]','input_identity':'Q(1-zeta^-i)=Q(1-zeta^i) from zeta preserving the pointed Abel curve and Q(-a)=Q(a); inherited 4D=0 overF243','Frobenius3_signed_index_cycle':cy,'actual_cycle_descent':'The sum of the five conjugate integral image cycles is Frobenius invariant and descends as a cycle D0 overF3, with res(D0)=D.','integral_transfer_bound':'cor(res(4D0))=20D0=0; no unsupported division by5 in integral Chow.','four_torsion_lift':'T=5D0 satisfies4T=0 overF3 and res(T)=5D=D since4D=0. Thus the actual geometric two-primary class has a four-torsion F3-defined representative.','target_consequence':'For this geometric D, the F3-fixed (Z/2)^2 target is relevant; the larger F243-fixed (Z/2)^10 target remains the correct ambient target for arbitrary F243-defined classes.','D_value_computed':False,'required_operand':'An explicit Bloch/Bockstein cochain coming from a rational-equivalence chain, not an arbitrary finite-level cohomology vector.','automatic_promotions':0})
print('PASS exact norm63 composition and CM11 signed Frobenius descent')
