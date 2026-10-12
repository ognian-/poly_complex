"""Freeze root research candidates; this does not admit their mathematics."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[4]
D=Path('campaign-code/theory384/root/prismatic')
def pin(p):
    p=Path(p); b=(R/p).read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
    p=R/p; b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    if p.exists(): assert p.read_bytes()==b,p
    else: p.write_bytes(b)

common=dict(schema='ReviewedTypedMathematics-v1',campaign='Theory384',
    integration_lane='root',record_kind='scoped-result',root_adjudicated=False,
    root_adjudication_required=True,semantic_executable=False,native_ports=0,
    native_input_inferred=False,receiver_scope_binding=False,full_parent_closed=False,
    original_completion_tests_pending=True,automatic_promotions=0,
    parents=['prismatic-filtered-native-receiver'],
    watched_facets=['t369-nonsplit-finite-filtered-minor-specialization',
                    't371-finite-DVR-to-actual-prismatic-tower'])
rows=[]
specs=[
('t384-CM-Nygaard-derived-Witt-comparison-failure',
 'Derived completed Witt specialization of the original CM source',
 'For the reviewed actual elliptic CM Nygaard source, the Roos completion defect B has no3-torsion and B/3=Q, with mQ=0. Flatness and idempotence of m imply k derived-tensor Q=Q. Consequently D=(W derived-tensor Rlim L_s)^completed has H0=W^2 and H1=B_W, where B_W is complete3-torsion-free and B_W/3=Q. The derived limit of the specialized finite tower is zero, so the completed comparison is not an isomorphism. The original geometric odd shift is retained.',
 ['derived-limit-proof-v1.md','finite-roos-checks-v1.json','file-interface-checks-v1.json'],
 ['Ordinary derived modules with derived3-completion, not a solid or topological realization.',
  'Actual finite geometric adapter and nonzero-mod3 period generators from independently reviewed Theory383 are required.',
  'Nonzero Q requires additional field hypotheses; no arbitrary-C nonvanishing or dimension claim.',
  'Finite Roos certificates do not execute the infinite derived category.'],
 'Determine Q for the specified actual field, construct the solid/topological realization and compare it with the ordinary derived failure; extend arithmetic descent and produce an original-carrier tensor map.',
 ['CM-Nygaard-Roos-and-residue-controls']),
('t384-CM-elliptic-Lubin-Tate-arithmetic-descent',
 'Actual CM elliptic Galois descent over Q3(i)',
 'For E:y^2=x^3-x the full special endomorphism[-3] is(x^9,y^9), identifying its actual formal group as Lubin–Tate for pi=-3. If t is the retained reviewed CM period and chi the actual Tate character, the cohomological descent over G_Q3(i) in the retained eigenbasis is diag(u_g h_g,phi(u_g h_g)) times g, with u_g=g(t)/t and h_g=conjugate(chi(g))^-1. Integral units, Frobenius compatibility, cocycle and divided-Frobenius target twist are checked in the written proof.',
 ['cm-descent-proof-v1.md','lubin-tate-probe-v1.json','lubin_tate_probe_v1.py'],
 ['Character orientation is fixed by gP=chi(g)P; H1 is contragredient.',
  'Retain a period and Tate basis; no numerical arbitrary-Galois-element algorithm.',
  'Only the CM-field subgroup G_Q3(i) is constructed; the remaining G_Q3 coset is pending.',
  'Filtered exactness erratum remains operative; a formal Frobenius square alone cannot identify arithmetic descent.'],
 'Supply actual conjugation and character compatibility for the remaining G_Q3 coset, then an arithmetic filtered/solid comparison on the original receiver; numerical period realization remains separate.',[]),
('t384-CM11-elliptic-H1-slope-separator',
 'Actual CM11 crystalline slope obstruction at3',
 'For A11=Jac(y^2=x^11-1), direct counts over F_(3^n),n=1,...,5 give(4,10,28,82,364) and zeta numerator1+24T^5+243T^10. Its Newton slopes are1/5 and4/5, each fivefold; CM orbit fractions agree independently. The elliptic source has slope1/2, so no nonzero rational crystalline H1 morphism exists between them. Accepted absolute simplicity also excludes characteristic-zero abelian-variety maps in either direction.',
 ['cm-descent-proof-v1.md','cm11-specialization-probe-v1.json','cm11_specialization_probe_v1.py'],
 ['Good reduction and smooth-proper finite-field comparison are explicit mathematical inputs.',
  'Direct H1/abelian-map obstruction does not exclude higher tensor correspondences or cycles.',
  'No original poly/CM11 geometric map is inferred from matching finite window valuations.'],
 'Construct and test higher tensor or correspondence routes to the actual CM11/poly carrier, with weight, slope, integral lattice and cycle effectivity retained; direct elliptic H1 maps are excluded on this receiver.',[])]
for ident,title,statement,files,guards,residual,services in specs:
    rows.append(dict(common,id=ident,title=title,statement=statement,guards=guards,
        remaining_operand=residual,proposed_callable_services=services,
        evidence=[pin(D/f) for f in files]+[pin(D/'sources/source-read-manifest-v1.json'),pin(D/'search-feedback-v1.json')]))
freeze(Path('campaign-code/theory384/root/candidate-records-v1.json'),dict(records=rows,root_adjudicated=False,automatic_promotions=0))
freeze(D/'effort-v1.json',dict(schema='EstimatedSubstantiveResearchEffort-v1',
    unit='retrospective relative effort estimate, not measured wall time',
    substantive_units=6,protected_source_implementation_units=2,
    protected_work=['New finite actual-source Roos/nilpotent-cutoff and valuation-tail checker with changed/hostile tests.',
                    'Actual elliptic Lubin–Tate endomorphism and formal-series implementation.',
                    'Actual CM11 changed-prime point counts and Newton/CM-orbit comparison.'],
    excluded=['Source-search cache repair','Publication, pinning, packaging and bookkeeping'],
    automatic_promotions=0))
files=[pin(p.relative_to(R)) for p in sorted((R/D).rglob('*'))
       if p.is_file() and '__pycache__' not in p.parts and p.name!='primary-seal-v1.json']
files.append(pin('campaign-code/theory384/root/candidate-records-v1.json'))
freeze(D/'primary-seal-v1.json',dict(schema='Theory384RootPrismaticPrimarySeal-v1',
    files=files,mathematical_families=3,proposed_services=1,
    authority='Root-authored research candidates, independent review and manual admission pending',
    automatic_promotions=0))
print(json.dumps(dict(status='CANDIDATE-PACKET-FROZEN',records=3,files=len(files))))
