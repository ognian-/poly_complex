# Theory347 — independently reconstructed integral exterior segment

This supplement follows the frozen constructor phase31805ca6a. Fresh skeptical
review of the field-guarded example found primitive integer Smith images.
The direct coefficient equations already retained in theory347-primary.md
also prove a finite integral result. Root adjudicates that result here;
automatic_promotions=0. Neither earlier evidence nor the source's field-only
Schreyer algorithm is rewritten. The executable port still rejects an integral
generic-algorithm cast.

Let E_Z=Z<x,y>/(yx+xy,x²,y²), free on1,x,y,xy as an abelian group, with
all modules left modules. Use the same basis-image arrays

    d1=(x,y),
    d2=[[x,y,0],[0,x,y]],
    d3=[[x,y,0,0],[0,x,y,0],[0,0,x,y]].

For a left coefficient tuple, multiplication precedes each displayed basis
image: d1(a,b)=ax+by and d2(a,b,c)=(ax+by,bx+cy). This is not ordinary
right-linear matrix application. Anti-commutation and both square relations
give d1 d2=d2 d3=0 integrally.

Write a=a0+ax x+ay y+axy xy, similarly for b,c. The d1 kernel equations
are a0=b0=0 and bx=ay. Consequently ker d1 is the free abelian group on

    x e1, y e1+x e2, y e2, xy e1, xy e2.

The first three vectors are d2's columns; multiplying the first column on
the left by y produces -xy e1 and the third by x produces xy e2.
Thus im d2=ker d1 over Z, with no division or saturation assumption.

The d2 kernel equations are a0=b0=c0=0, bx=ay and cx=by. Its free abelian
basis is

    x e1, y e1+x e2, y e2+x e3, y e3,
    xy e1, xy e2, xy e3.

The first four are d3's columns. Multiplication by y of columns1 and2
produces -xy e1 and -xy e2; multiplication by x of column4 produces
xy e3. Therefore im d3=ker d2 integrally. Finally im d1 is the primitive
augmentation ideal with abelian basis x,y,xy, and its cokernel is Z.

This proves exactness at E_Z, E_Z² and E_Z³ of

    Z <- E_Z <- E_Z(-1)² <- E_Z(-2)³ <- E_Z(-3)⁴.

Its image ranks are3,5,7, with primitive images and hence nonzero integer
Smith factors all1. Kernel d3 is free of rank9; no next map, full infinite
resolution or arbitrary integral Groebner construction is asserted.
The fresh review's Smith reconstruction is an alternate exact check;
the coefficient proof is the authority for this integral claim.

The chosen PBW presentation, augmented squares and sign-preserving finite
lifts from theory347-primary.md remain available. The selected source
2609.37610 and its general algorithm keep their own field, ordering and
external-correctness dependencies. This finite integral shadow is an
independently constructed receiver result, not a relaxation of those guards.
Its useful next test is a native map from an actual relation-complex module
into this graded integral receiver, preserving orientation and coefficient
grading; resemblance between the two complexes is not such a map.
