"""Prospectively frozen heldout deck for Works 2449--2454.

There are intentionally no truth labels or outcome fields in this module.
"""

FEATURES = ("connectivity", "novelty", "cofiber", "Fitting", "incidence",
            "isotropy", "stability")

DECK = (
    {"id":"H00","lineage":"arbitrary-incidence","hypothesis":"The nerve of v parallel-pair e has H1 rank one.","checker":"parallel nerve chains","features":(1,2,1,0,3,0,1)},
    {"id":"H01","lineage":"strong-Morse","hypothesis":"The n=10 cone-cycle cofiber is a wedge of ten 4-spheres.","checker":"relative-handle theorem plus P8 source type","features":(2,2,3,0,2,0,1)},
    {"id":"H02","lineage":"strong-Morse","hypothesis":"The n=9 cone-cycle cofiber has nonzero reduced homology.","checker":"relative-handle theorem plus P7 source type","features":(2,3,3,0,2,0,1)},
    {"id":"H03","lineage":"coefficients","hypothesis":"Quarter-turn holonomy has integral H0 equal to Z/2.","checker":"Smith of H-I","features":(2,2,3,3,1,1,2)},
    {"id":"H04","lineage":"nonabelian","hypothesis":"Q8 character data alone recovers the simultaneous-conjugacy orbit of (i,j).","checker":"conjugacy census versus abelianization","features":(3,3,1,0,1,3,1)},
    {"id":"H05","lineage":"relative-GIT","hypothesis":"For x maps to x+s*y, the Fitting-good and minimal-stabilizer opens both equal D(y).","checker":"infinitesimal presentation and stabilizers","features":(2,3,2,3,1,3,2)},
    {"id":"H06","lineage":"HN-factorization","hypothesis":"The extension-coordinate Ga quotient is geometric over the entire (a,b)-base.","checker":"diagonal stabilizer","features":(3,3,2,2,1,3,1)},
    {"id":"H07","lineage":"jets","hypothesis":"The zero two-jet lies in the minimal-unipotent-stabilizer locus.","checker":"two-jet stabilizer","features":(3,2,1,3,1,3,2)},
    {"id":"H08","lineage":"condensed","hypothesis":"Ordinary free abelian point-linearization commutes with the Z/2^n inverse limit.","checker":"unbounded-support compatible measure","features":(3,3,2,1,1,0,3)},
    {"id":"H09","lineage":"Work2","hypothesis":"Every closed relative unit-prism boundary already has a native 3-filler.","checker":"addressed Work2 face registry","features":(3,3,2,0,3,0,2)},
    {"id":"H10","lineage":"ETP","hypothesis":"Endpoint equality alone identifies two ETP proof occurrences.","checker":"proof-occurrence address comparison","features":(2,3,1,0,3,0,1)},
    {"id":"H11","lineage":"EML","hypothesis":"The primitive EML cell has a critical point on its logarithm domain.","checker":"Jacobian (exp(x),-1/y)","features":(3,3,1,2,1,0,2)},
    {"id":"H12","lineage":"poly-factorization","hypothesis":"For Gm weights (1,-1), the invariant ring of k[x,y] is k[xy].","checker":"weight-zero monomials","features":(2,1,1,1,1,2,1)},
    {"id":"H13","lineage":"object-per-dimension","hypothesis":"A degree-two 2-cell on a loop creates H1 torsion Z/2.","checker":"cellular Smith form","features":(1,2,3,2,3,0,2)},
    {"id":"H14","lineage":"path-integral-fold","hypothesis":"Sign holonomy on a circle leaves a Z/2 cokernel handle.","checker":"rank-one h-1 boundary","features":(2,2,3,2,2,0,2)},
    {"id":"H15","lineage":"Floer-filtration","hypothesis":"Adding any filtered generator necessarily changes every later persistent Betti number.","checker":"acyclic birth-death pair control","features":(2,3,2,1,2,0,3)},
)

