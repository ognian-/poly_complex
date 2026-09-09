# The `C5` Taylor carrier is a differential graded algebra

Status: established at Work 2198.

Let `m_I` be the least common multiple of the five `C5` Stanley--Reisner
generators indexed by `I`, with `m_empty=1`.  The augmented Taylor basis has
one generator `e_I` in degree `|I|`, including the unit `e_empty`.  Its
differential is

`d(e_I)=sum_r (-1)^r (m_I/m_(I-r)) e_(I-r)`.

For disjoint `I,J`, define

`e_I e_J = sign(I,J) (m_I m_J/m_(I union J)) e_(I union J)`,

and set the product to zero when the index sets meet.  Exact sparse
polynomial arithmetic verifies on all 32 basis cells that `d^2=0`, verifies
the unit and graded commutativity on every pair, associativity on all 32^3
triples, and the graded Leibniz identity on every pair.

This supplies the multiplication that the previous additive Taylor--Morse
fold lacked.  Coefficients are retained as exponent vectors in
`Z[x0,...,x4]`; setting them all to one is only a specialization and is not
used to prove the polynomial identities.
