from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory402/integral-history/marked-residue-extension-v1.json'));C=matrix(ZZ,old['compact_H3_action']);B=matrix(ZZ,old['residue_extension_block']);n=80
# Minimal residue overlattice making the two obstruction vectors3-divisible.
R=ZZ**n;gens=list(identity_matrix(QQ,n).rows())+[B.column(0)/3,B.column(1)/3];L=span(gens,ZZ);T=L.basis_matrix().T;assert abs(T.det())==QQ(1)/9;Bnew=T.inverse()*B;assert Bnew in MatrixSpace(ZZ,80,4);Bnew=matrix(ZZ,Bnew);X=matrix.zero(ZZ,80,4);X[:,2]=-Bnew[:,0]/3;X[:,3]=-Bnew[:,1]/3;assert Bnew+X-X*C==0
assert matrix(GF(3),B[:,0:2]).rank()==2
F=block_matrix([[C,matrix.zero(ZZ,4,80)],[Bnew,identity_matrix(ZZ,80)]]);U=block_matrix([[identity_matrix(ZZ,4),matrix.zero(ZZ,4,80)],[X,identity_matrix(ZZ,80)]]);assert (U.inverse()*F*U)[4:,:4]==0
G=T.T*T;assert G!=identity_matrix(ZZ,80) and G.det()==QQ(1)/81
out={'schema':'Theory403MinimalResidueOverlattice-v1','actual_original_receiver':'H3(U,Z)withactualfixed-open shearcocycleB, compactactionC andretained80linkmarks','minimal_residue_overlattice':'Lprime=Z80+Z(B0/3)+Z(B1/3)','index_over_original_residue_lattice':9,'minimality_proof':'Foranysplitting afteraresidueoverlatticeLprime, B+X-XC=0forces3X2=-B0 and3X3=-B1. ThusB0/3,B1/3mustbelongtoLprime. Theirreductionsareindependentmod3, soindex≥9; thedisplayedlatticeattains9.','exact_basis':[[str(x)for x in row]for row in T.rows()],'new_cocycle':[[int(x)for x in row]for row in Bnew.rows()],'integral_split_in_new_lattice':[[int(x)for x in row]for row in X.rows()],'full_cocycle_split':True,'changed_residue_Gram':[[str(x)for x in row]for row in G.rows()],'Gram_determinant':'1/81','hostile':'Theoriginalintegrallatticehasnoequivariantsplit. Thisindex9overlatticeisachangedintegralstructure,nottheoriginalWork2integralperiodlattice; discardingGramchangeerases thecost.','automatic_promotions':0}
(D/'residue-minimal-enlargement-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSminimalindex9overlattice; exactequivariantsplit; Gramdet1/81')
