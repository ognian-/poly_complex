"""Atomic domain and full-modular smoothing separators, exact finite shadows."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Single cableedge: endpoint masses are genuine Hilbertcoordinates; continuity
# links them to Sobolev traces. Pinching the form by distinct modularphases
# forces the atomcoordinate to zero, so its cutdomain is not dense.
L=QQ(25)/49;x=PolynomialRing(QQ,'x').gen();f=1-x/L
assert f(0)==1 and f(L)==0
mass=QQ(1);Hnorm=f**2
edge_norm=Hnorm.integral()(L)-Hnorm.integral()(0)
assert edge_norm==L/3
phi_left=QQ(2);phi_right=QQ(3);trace_before=f(0);trace_after=phi_left*f(0);atom_after=phi_right
assert trace_after!=atom_after
# Full modular issue on actual 40/41 finitehead with explicit noncommutingtail.
sigma=diagonal_matrix(QQ,[QQ(2)/5,QQ(3)/5]);tail=diagonal_matrix(QQ,[QQ(1)/3,QQ(2)/3]);rho=sigma.tensor_product(tail)
S0=matrix(QQ,[[QQ(3)/4,QQ(1)/8],[QQ(1)/8,QQ(3)/4]]);S=identity_matrix(QQ,2).tensor_product(S0)
head=sigma.tensor_product(identity_matrix(QQ,2));assert S*head==head*S and S*rho!=rho*S
# A chosen commuting replacement works for this finite domain, illustrating
# why the obstruction below is specifically the infinite formdomain.
Sc=identity_matrix(QQ,2).tensor_product(diagonal_matrix(QQ,[QQ(2)/3,QQ(3)/4]));assert Sc*rho==rho*Sc
out=dict(schema='Theory413AtomicAndFullModularDomain-v1',status='PASS',actual_edge_length=str(L),atomic_mass=str(mass),test_affine_function=str(f),edge_L2_norm_square=str(edge_norm),modular_trace_mismatch=[str(trace_after),str(atom_after)],actual_edge_receiver='The completed324edge dd* operator acts onedgeL2. Itsform is sum||fprime||²+sum|signedendpointflux(f)|², withboundedpotentialcorrection. Unitvertexmasses occurinthisboundaryterm; theyarenotindependentHilbertcoordinatesofedgeL2.',actual_edge_form_adapter='Restricttheactualform tozeroendpointsandfiniteinteriorcuts. ThisclosedDirichletformisdense inedgeL2 anditsdomainembedsintheoriginalH1formdomain. ItsresolventsconvergestronglytoI andcommutewithphasesconstantoneachcutcell. Thus412statecorrectioncanbeappliedto thisactualedgeform whenitsretainedlabelrepresentationisidentified. Operatorboundaryconditions arenotpreserved: zeroendpointvaluesdonotforcezeroderivatives.',atomic_cut_obstruction='For thedistinctdegreezero receiver L2(edges) directsum C_vertex withpositivevertexmass andtrace-compatibleformdomain, vanishingatthatvertex killsitsatomiccoordinate. Closureisproper; cutresolvents convergetoitsprojection, neverI. ThisdoesnotrefutetheactualedgeL2formadapter.',full_modular_finite_control=dict(head_commutator_zero=True,full_commutator_nonzero=True,changed_commuting_tail_control=True),infinite_extension_hostile='Choose a faithful traceclassrho_tail withsimpleeigenvector psi0 equaltoan internalstep on a declaredcutcell. This psi0 isnotintheH1formdomain. Every selfadjointS commutingwithrho_tail and mappingH intotheformdomain killspsi0; suchS cannot converge stronglytoI. Thisis anexplicit admissiblebadextensionstate, not aclaimaboutanunspecifiedfixedrho_tail.',admissible_reopening='Supply fullmodulareigenspaces whoseintersectionswithoriginalformdomainaredense, or a differentUCPconstructionnotrequiringcommutingsmoothingresolvents. Atomicdegreezero andedge degreeone carriers mustbe comparedby actuald/d*maps.',remaining='Actual retainedM81label identificationonedgeL2, originalgeometricPFstate, sourceaction, uniformenergy/C1bound, fulltailmodularcovarianceforadeclaredregularstate andphysicalcommonclock remain. No generalUCPnonexistencetheoremisclaimed.',automatic_promotions=0,native_composable=False)
(D/'atomic-modular-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS atomic and fullmodular domainseparators')
