from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;n=6;S=matrix(ZZ,n,n,{((i+1)%n,i):1 for i in range(n)});I=identity_matrix(ZZ,n);Z=zero_matrix(ZZ,n)
d1=block_matrix([[S-I,Z,S**3-I,Z]]);d2=block_matrix([[Z],[S-I],[Z],[S**3-I]])
K=d2.transpose().right_kernel_matrix();A=matrix(ZZ,K.transpose().solve_right(d1.transpose()).transpose());D,U,V=A.smith_form();r=A.rank();H=matrix(ZZ,V.inverse()[r:,:]*K);assert H.nrows()==14
Deck=block_diagonal_matrix([S]*4);Ht=H*Deck;full=matrix(ZZ,list(d1.rows())+list(H.rows()));T=matrix(ZZ,[list(full.transpose().solve_right(x)[-14:])for x in Ht.rows()]);assert T**6==1
N=2*identity_matrix(ZZ,14)+T-T**2-2*T**3-T**4+T**5;E=N/6;assert E**2==E and E.rank()==4 and N*N==6*N
den=lcm(x.denominator()for x in E.list());assert den==6
out=dict(source='Connected6sheetunramifiedcover ofregularhyperbolicoctagongenus2surface, chi=(zeta6,1,-1,1)',algebraic_realization='CompactRiemannsurfacecover uniquelyalgebraic; deckmapsalgebraic; Jacobianprojective',genus=7,H1rank=14,deck_H1=[list(map(int,r))for r in T.rows()],primitive6_numerator=[list(map(int,r))for r in N.rows()],projector_denominator=int(den),projector_rank=4,cycle='(2Delta+Gamma_g-Gamma_g2-2Gamma_g3-Gamma_g4+Gamma_g5)/6 inCH1(Ctilde×Ctilde)_Q',target='A6=image(N:Jac(Ctilde)→Jac(Ctilde)), abeliansurface withinducedpolarization',full_character_action={'1':0,'-1':0,'primitive3':0,'primitive6':1},complex_chi_dimension=2,actual_proper_cycle=True,harmonic_cellular_gauge_identity_claimed=False,centered_prime19_retained=True,original_higher_Gale_target_identified=False,automatic_promotions=0)
(P/'character-proper-projector-v1.json').write_text(json.dumps(out,indent=2));print('PASS',den,E.rank())
