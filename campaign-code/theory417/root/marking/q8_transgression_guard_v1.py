"""Actual central lift kills the twisted invariant Hom term."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
mp='campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json';qp='campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz';hp='campaign-code/theory417/root/marking/q8-bar-H2-v2.json'
m=json.loads((ROOT/mp).read_text());q=json.load(gzip.open(ROOT/qp,'rt'));h=json.loads((ROOT/hp).read_text());z=m['original_central_minus1_label'];lift=matrix(QQ,2,2,q['actual_section_lifts'][z]);R=matrix(ZZ,m['right_representation'][str(z)]);L=R.inverse().transpose()
assert lift==-identity_matrix(QQ,2) and L==-identity_matrix(ZZ,8)
assert q['quotient_multiplication'][z][z]==m['original_identity_label']
assert all(lift*matrix(QQ,2,2,a)==matrix(QQ,2,2,a)*lift for a in q['actual_section_lifts'])
assert h['H2_torsion_invariants']==[2]*4 and m['H1_torsion_invariants']==[2]*4

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory417OriginalQ8TwistedTransgression-v1',status='EXACT_CENTRAL_LIFT_AND_WRITTEN_FIVE_TERM_ARGUMENT',automatic_promotions=0,
 inputs=[pin(ROOT/p)for p in [mp,qp,hp]]+[pin(Path(__file__))],actual_central_label=z,actual_central_lift=list(map(str,lift.list())),module_central_action='-I8',
 original_N_abelianization_central_action='identity: conjugation by actual -I2 fixes every N matrix, independently of presentation',
 invariant_Hom_Nab_M=0,
 proof='For Q8-equivariant phi:N_ab->M, phi(n)=phi(z.n)=z.phi(n)=-phi(n). M is torsion-free, so phi=0. N acts trivially on M by the actual quotient representation. The Lyndon-Hochschild-Serre five-term sequence therefore gives H1(G_Q8,M)=H1(Q8,M)=(Z/2)^4 and an injective inflation H2(Q8,M)=(Z/2)^4 -> H2(G_Q8,M). The transgression domain is zero.',
 H1_original_restricted_preimage_invariants=[2,2,2,2],H2_original_restricted_preimage_injected_subgroup=[2,2,2,2],transgression_domain_rank=0,
 hostile='With trivial coefficient central action +I, the equation is phi=phi and this vanishing argument gives no conclusion. No coefficient-one obstruction is inferred.',
 guards=['No extension of chosen E8 module to the full120 quotient.','The zero twisted transgression cannot detect the known nonsplitting of the actual Q8 extension; nonsplitting and coefficient-one targets remain distinct.','Only a subgroup of H2 of the preimage is computed. Cellular/bar/cup/deRham comparison and full originaltotalH6 remain open.'])
p=D/'q8-transgression-guard-v1.json';assert not p.exists();p.write_text(json.dumps(o,indent=2)+'\n');print(o['status'])
