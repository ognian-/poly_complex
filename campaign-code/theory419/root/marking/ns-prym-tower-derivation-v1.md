# Four actual Prym receivers in the retained Haar tower

This is a further execution of source2609.17703v1 on the same actual cover,
after the first central-Prym result exposed its intermediate quotient maps.
It is submitted for review, with the compact cellular construction as input.

Each index-two inclusion H_child⊂H_parent in the retained right subgroup
chain is normal in its parent. Hence it gives an actual connected degree-two
map C/H_child→C/H_parent of smooth compact curves. Lift the same planar
rose and cap its actual monodromy cycles on each quotient. The genus sequence
is1,5,13,25,49. The explicit integral H1 pushforwards and intersection forms
are stored, as are their primitive kernels. These kernels are the H1 lattices
of the connected norm-kernel Pryms, not arbitrary rational detail spaces.

| map of genera | branch degree | Prym dimension | induced polarization |
| --- | --- | --- | --- |
|5→1|8|4|(1,1,1,2)|
|13→5|8|8|(1,1,1,2,2,2,2,2)|
|25→13|0|12|(2,…,2),12 entries|
|49→25|0|24|(2,…,2),24 entries|

There are two independent computations of each displayed polarization type.
First, restrict the actual source intersection form to the integral kernel
of H1 pushforward and take its Smith invariants. Second, compute the finite
index of pushforward H1 in the target lattice. Its dual is ker f* on the
target Jacobian2-torsion. For the two ramified maps, pushforward is primitive
and this kernel is zero. For the two unramified maps, it is an explicitly
embedded one-dimensional F2 kernel. Source17703 then gives

    ker(lambda_P) = (ker f*)^perp / ker f*.

The resulting number of polarization entries2 is g_target−dim_F2(ker f*);
the other entries are1. This agrees with all four integral restrictions.
Riemann–Hurwitz independently gives the branch degrees8,8,0,0.

An explicit hostile control distinguishes ramified from étale characters.
Choose one lift of every quotient vertex and record the lift-switch bit on
each rose edge. For the étale maps it kills every capped face and represents
the nonzero compact two-torsion character. For each ramified map it evaluates
nontrivially on eight capped faces, so it is not a compact cohomology class
and cannot be used as a Pic0[2] line. Ignoring these branch values would give
the wrong induced polarization. This distinction is exactly why a fiber
binary hierarchy cannot replace the compact geometric construction.

The dimensions4,8,12,24 match half of the successive rational H1 detail
ranks8,16,24,48, but their integral embeddings in the top curve involve
pullback degrees and possible torsion. The direct-sum Haar decomposition is
therefore not promoted to a product of principally polarized abelian varieties.
Explicit algebraic intermediate equations, isogeny kernels, period matrices
and comparison with original Work2/K3/octic markings remain next producers.
