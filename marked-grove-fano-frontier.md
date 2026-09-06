# Marked-grove Fano frontier

Status: exact obstruction frontier proved; universal regularity remains open.
Date: 2026-09-06.

Work 1537 proves that every matroidal generalized marked-grove support is
binary.  Tutte's excluded-minor theorem then specializes sharply:

\[
 M\text{ is regular}
 \quad\Longleftrightarrow\quad
 M\text{ has no }F_7\text{ or }F_7^*\text{ minor}.
\tag{FF.1}
\]

The \(U_{2,4}\) branch has disappeared because it cannot be a marked-grove
minor.  Since binary HPP and even binary WHPP are equivalent to regularity,
the same two obstructions are the exact stability-support frontier.  The
WHPP statement is a matched transfer of Brändén--González D'León,
Theorem 1.4 (`arXiv:0906.1071`); it is not silently reproved by enumeration.

The executable sieve reconstructs the fundamental binary representation
from a chosen basis, checks every candidate basis over \(\mathbb F_2\), and
then searches deletion/contraction minors while retaining a shortest
labelled word.  On seven elements, \(F_7\) is recognized as the unique
simple rank-three binary matroid with 28 bases; the dual test is performed
after complementing bases.  Thus no graph naming or preferred labelling is
built into the observer.

Controls include \(F_7\), \(F_7^*\), a relabelled Fano plane, loop and coloop
extensions with one-step obstruction certificates, and the regular graphic
matroid of \(K_4\).  They establish that the sieve detects the intended
minor boundary without rejecting a graphic control.

Equation (FF.1) is a decision frontier, not the desired universal theorem.
It says exactly what the prospective corpus must try to realize or exclude:

\[
 \boxed{F_7\text{ and }F_7^*\text{ are the only live marked-grove
 regularity obstructions}.}
\]

> **Freeze evidence, not ontology.**
