# A source-triggered exp-plus-log macro with retained branch and inverse

Let F(z)=exp(z)+log(z) on a declared logarithm branch with
log(2z)=log(z)+log2 and log(3z)=log(z)+log3. The principal branch off the
nonpositive real axis has this property. The literal constants log2 and log3,
and rational division, are required operations; a constant-free grammar is
a different receiver. Put

    A=F(2z)-F(z)-log2, B=F(3z)-F(z)-log3.

Writing x=exp(z) gives A=x^2-x, B=x^3-x and B-A=x*A. Hence

    exp(z)=(B-A)/A

where A!=0, equivalently exp(z)!=1. This is an actual rational expression
in three F values and the named constants. It supplies no complex extension
across a wrong logarithm sheet or a zero denominator. Positive real z is an
entire admitted chart because exp(z)>1. For arbitrary real input w, a retained
positive translation c with w+c>0 gives exp(w)=exp(w+c)/exp(c) using this
chart twice; the choice and domain of c remain part of the construction.

The retained inverse F^-1 on real inputs is also an actual smooth law:
F:(0,infinity)->R has derivative exp(z)+1/z>0, tends to minus infinity at
zero and plus infinity at infinity, so the intermediate value theorem and
inverse function theorem give a unique globally real-analytic inverse H.
Its derivative is H'(w)=1/(exp(H(w))+1/H(w)), with H(w)>0. This is an honest
implicit inverse and its jet identity; no finite elementary formula for H
is inferred. Admitting H as a primitive inverse must retain this domain.

The exact polynomial probe checks the macro without floating evaluation of
transcendentals. It uses five nontrivial rational values of x and the two
denominator-zero hostiles. Source reading triggered this reconstruction;
the frozen original EML questions precede retrieval. The macro alone neither
classifies all generated laws nor proves a nongenerator invariant, periodic
cosine realization, an original-poly object law, or an invertible Fold
history quotient. Those full parents and their original actions survive.
