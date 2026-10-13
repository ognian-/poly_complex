"""Actual current record work groups and conservative shared-claim quotient."""
from support_core_v1 import *
S='campaign-code/theory401/root/selected-records-input-v4.json'
def main():
 need(pin(S)['sha256']=='d4b47d348285a6d79f0b7534dc282915f9b89fa4b1cbc31f95fc3c8e7ce55c8b','Root selection changed')
 rows=json.loads((R/S).read_bytes())['records'];by={r['ordinal']:r for r in rows};rid=lambda n:by[n]['id']
 need(sorted(by)==list(range(1,76)),'Complete current selection required')
 specs=[
 ('Original Work2 integer-sector crossing and complete secondary point',[1,54,55]),
 ('Actual cellular contractions, retained top marks and reduced Hom lifting',[2,3,16,37,46,60]),
 ('Unaugmented arithmetic homotopies, building coefficients and clique carriers',[4,25,38,73]),
 ('Degree-twelve integral LEFT syzygies and next relations',[5]),
 ('Initialized tubes, affine-branch obstructions and degree-preserving histories',[6,36,40,44,53,63]),
 ('Full metric and jet transport, retained integral memory and cable envelopes',[7,39,52,56,61,72,75]),
 ('Exact original Thorin perpetuity, finite arithmetic and mixture obstruction',[8,11,13,14,30,41,49,65]),
 ('Actual coupled NPT improvements and fixed-reference phase derivatives',[9,45]),
 ('PB domains, full star spectrum, hierarchical support and RN heat obstruction',[10,34,35,62,64,70,71,74]),
 ('Full Heisenberg theta crossing, compact force and conditional detail',[12,28,58,59,67]),
 ('Nonreduced puncture fibres and the complete conductor group law',[15,21,22]),
 ('Exceptional surface producers, CM15 Weil level and bounded donor searches',[17,18,19,68]),
 ('Actual moment normal holonomy and Maslov-four response obligations',[20]),
 ('Effective K3 donor-curve maps and fixed-leading-class Ext obstruction',[23,24,29,32,33]),
 ('Singular Witt torsion tapes and explicit one-form Frobenius lifts',[26,27,48]),
 ('Marked Cech Frobenius, rational Chow, elliptic quotients and signed Picard',[31,42,43,47,50,51,57,66,69])]
 need(sorted(n for _,ns in specs for n in ns)==list(range(1,76)),'Work partition')
 cap=json.loads((R/'campaign-code/theory401/prep/predecessor-capture-v1.json').read_bytes());first=cap['first_work_number'];need(first==42203,'Predecessor work number')
 groups=[dict(number=first+i,title=t,record_ids=[rid(n)for n in ns])for i,(t,ns)in enumerate(specs)]
 # The field stores one family per whole row. A row with several genuine
 # producers therefore joins their families conservatively. No independence
 # claim follows from distinct connected components.
 producer_sets=[('Work2 exact crossing',[1,7,37,54,55]),('completed SDR',[2,3,16,37,46,53,60]),('arithmetic composition',[4,53,73]),('LEFT degree12',[5]),('five initialized tubes',[6,36]),('original Thorin and affine-readout consumers',[8,11,13,14,30,40,41,44,49,63,65]),('nine-variable NPT',[9,45]),('rapid PB domains',[10,34,62,70]),('RN compact commutant',[10,34,35,62,70,71,74]),('theta and compact D3',[12,28,36,58,59,67]),('nonreduced conductor and punctures',[15,21,22]),('CM15 product obstruction',[17,68]),('CM19 monodromy',[18,68]),('bounded cubic sieve',[19]),('moment connection',[20,33]),('effective K3 donor maps',[23,24,29,33,52]),('fixed leading Ext',[24,32,33]),('building coefficient action',[25,67]),('singular Witt',[26,27,48,67]),('original marked Cech',[31,43,51]),('algebraic fixed-open shear',[7,39]),('Hermitian norms',[43,47,69]),('rational CM11 Chow',[43,50,51,57,68,69]),('anchor retained basis',[46,52,56,72,75]),('cable envelope',[7,52,55,61]),('full star spectrum',[64]),('signed six-factor Picard',[43,51,66]),('AS elliptic isogeny',[42]),('all-good-prime CM15 sufficient Weil level',[17]),('retained completed CM11 all-power divisor theorem',[31]),('marked LF570 Nielsen and complete modified Gamma entropy',[34]),('actual sign-character centering over rings',[51]),('orientation and traced-Pauli controls',[52]),('literal Fin324 period kernel and computational adapter',[56])]
 parent={n:n for n in by}
 def find(n):
  while parent[n]!=n:n=parent[n]
  return n
 for _,ns in producer_sets:
  for n in ns[1:]:parent[find(n)]=find(ns[0])
 components={}
 for n in by:components.setdefault(find(n),[]).append(n)
 family_groups=[dict(ordinals=sorted(ns),representative=rid(min(ns)),shared_producers=[name for name,qs in producer_sets if set(qs)&set(ns)])for ns in sorted(components.values(),key=min)]
 family={rid(n):g['representative']for g in family_groups for n in g['ordinals']}
 coords=[['test'+str(n)+'-'+rid(n),rid(n),{k:by[n][k]for k in ['actual_receiver','statement','guards','remaining_operand']}]for n in range(1,76)]
 out=dict(schema='Theory401AdvisoryWorkGrouping-v2',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,selected=pin(S),mathematical_adjudication=pin('campaign-code/theory401/root/mathematical-adjudication-v3.md'),predecessor_capture=pin('campaign-code/theory401/prep/predecessor-capture-v1.json'),first_work_number=first,last_work_number=first+len(groups)-1,work_groups=groups,ordinal_groups=[dict(number=g['number'],ordinals=ns)for g,(_,ns)in zip(groups,specs)],families=family,family_groups=family_groups,family_count=len(family_groups),family_authority='Conservative connected components of shared actual claims and multi-producer row consumers; none are certified statistically independent. Mathematical atomic producer list is retained separately. This is a quotient of75 reference rows, not the two-family executable trajectory dataset or an independent experiment per binding.',atomic_shared_producers=[dict(name=name,ordinals=ns)for name,ns in producer_sets],coordinates=coords,coordinate_evidence={rid(n):by[n]['evidence']for n in by})
 save('proposed-grouping-v2.json',out)
 print('PASS',len(rows),'rows',len(groups),'works',first,first+len(groups)-1,len(family_groups),'conservative families')
if __name__=='__main__':main()
