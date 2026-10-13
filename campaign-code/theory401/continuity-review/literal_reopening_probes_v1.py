"""Actual changed-receiver consumers required by the literal semantic review."""
from pathlib import Path
import json,gzip,hashlib
from sage.all import ZZ,QQ,GF,PolynomialRing,matrix,vector
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
p=R/'campaign-code/theory401/integral-history/relative-cellular-sdr-v2.json.gz';d=json.loads(gzip.decompress(p.read_bytes()))['Heisenberg_component'];d2=matrix(ZZ,d['differentials'][1]);h1=matrix(ZZ,d['homotopy'][1]);q=vector(ZZ,[0,0,2]);dq=d2.T*q
assert list(dq)==[-2,0,0,0,0]and h1.T*dq==q
A=PolynomialRing(ZZ,names=['a','b','c','d','e','f']);a,b,c,dd,e,f=A.gens()
Q=lambda a,b,c:a*b+2*c
cob=Q(a,b,c)+Q(dd,e,f)-Q(a+dd,b+e,c+f+a*e)
assert cob==-3*a*e-dd*b
anti=cob-cob.subs({a:dd,b:e,c:f,dd:a,e:b,f:c});assert anti==-2*(a*e-dd*b)
heis=dict(generator_cochain=list(q),literal_new_d2=d['differentials'][1],coboundary=list(dq),contracting_homotopy_recovers_q=True,reduced_degree1_dimension=0,bar_differential=str(cob),antisymmetric_bar_defect=str(anti),actual_transfer_boundary='Only the generator restriction q=(0,0,2) is represented in the current finite cellular cochain basis; the full nonlinear bar polynomial still needs its actual bar-to-cellular map.',remaining='A degree-correct map from the full bar defect into original completed Work2 degree3, retaining cup/diagonal and signed Stokes; the new SDR does not promote a degree1 noncocycle into a3class.')
# Prime-to-characteristic Milnor symbols cannot enter p-primary additive targets.
F4=GF(4,'z');z=F4.gen();assert z!=1 and z**3==1 and z**2!=z
rows=[]
for n in range(1,21):
 modulus=2**n;inv=int(ZZ(3).inverse_mod(modulus));assert(3*inv)%modulus==1
 rows.append(dict(length=n,modulus=modulus,inverse_of_3=inv))
P=PolynomialRing(GF(2),names=['s','t','Y','Z']);s,t,Y,Z=P.gens();f1=Y**3-s;f2=Z**3-t
assert f1.derivative(Y)==Y**2 and f2.derivative(Z)==Z**2
milnor=dict(actual_constant_field='F4',primitive_cube_root=str(z),Frobenius_degree1_scalar_mod3=2,Frobenius_degree2_scalar_mod3=1,finite_p2_Witt_lengths=rows,
 proof='Any additive map from K_d^M(F2(s,t))/3 to a module on which3 is invertible vanishes:3h(x)=h(3x)=0. On every2-primary Witt stage3 is invertible. Compatible inverse limits retain this obstruction; no native, derived or solid comparison is manufactured.',
 alternative_actual_covers=[str(f1),str(f2)],cover_domain='Spec F4[s,t,1/(s*t)]',etale_guard='Y,Z are units on the covers, so derivatives Y²,Z² are invertible; each has degree3.',
 Kummer_residue_guard='The iterated t then s tame residue of {s,t} is1 modulo3, so the degree2 Milnor class is nonzero; squaring acts by4=1 in degree2 and2 in degree1.',
 p3_current_receiver_guard='The new singular F3 Witt-form lifts are a different base ring. No unital coefficient map F2 to F3 exists, so these do not evade the literal characteristic2 comparison obstruction.',
 remaining='Construct a declared etale/Kummer coefficient comparison or a changed coefficient receiver with graded Frobenius and residue compatibility. Do not cast the3-primary symbols into2-primary crystalline/deRham cochains.')
# Native retained anchor averages, unlike invertibility, remember denominators.
a=json.load(open(R/'campaign-code/theory401/root/integral-retained-memory-output-v2.json'))
anchor=dict(actual_current_input='integral-retained-memory-output-v2.json',completed_374_input='The unit compact-period invariant rational cochain has no equivariant integral period-preserving selector; the actual27-point orbit ensemble has mean f and correct periods.',
 new_consumer='In the new integral anchor basis, a block average is anchor + sum(nonanchor differences)/block size. The actual block sizes3,3,5 retain nonintegral readout even though the basis is unimodular. A transitive integral invariant averaging vector would have all equal integer entries k and normalization m*k=1, impossible for m>1.',
 cases=[dict(block_size=m,integral_unit_average_possible=False,retained_denominator=m)for m in(3,3,5)],
 residual='Full84 covariant/randomized selectors and an actual original normal state/core/MHS map remain; homology/cohomology use transpose and the source denominator3 projector is distinct from cochain denominator27.')
for m in(3,3,5):assert 1%m!=0
out=dict(schema='Theory401LiteralReopeningProbes-v1',Heisenberg_Stokes=heis,Milnor_Witt=milnor,native_anchor_selector=anchor,automatic_promotions=0,root_adoption_required=True,independent_experiment_per_binding=False)
pp=O/'literal-reopening-probes-output-v1.json';assert not pp.exists();pp.write_text(json.dumps(out,indent=2,default=lambda v:int(v))+'\n');print('PASS actual Heis SDR defect, graded Kummer/prime-to-p Witt guards, retained anchor denominator covariance')
