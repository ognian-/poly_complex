# Pipe/multi-cluster transition atlas

Status: finite transition-span theorem established at Work 2076.

The thirty bounded pipe/subword classes admit many exact multi-cluster prefix
charts.  At levels one through three there are 241 such charts:

\[
\begin{array}{c|ccc}
&k=1&k=2&k=3\\ \hline
A_2&4&11&24\\
A_3&8&40&154.
\end{array}
\]

Each chart is an embedding

\[
i_c:P_w\hookrightarrow K_{n,k}
\]

whose image is the complete facet stratum with a specified prefix
intersection.  For two charts of the same pipe class, the native comparison
is the addressed span

\[
K_{n,k}\xleftarrow{i_c}P_w\xrightarrow{i_d}K_{n,k'},
\tag{MC.76.1}
\]

not an assumed ambient automorphism.  The witness address gives an explicit
bijection between the two image sets and preserves and reflects every pipe
flip.  The 211 transitions from each previously selected minimal chart to
all its alternatives pass this test.

There is also a canonical stabilization.  Prepending a Coxeter block `c`
sends a facet `F` to

\[
S(F)=\{0,\ldots,n-2\}\cup(F+n-1).
\tag{MC.76.2}
\]

It is an ambient simplicial embedding from level `k` to `k+1`, and its image
is one of the enumerated charts.  Thirty-six selected-chart stabilization
steps occur before level three.

This atlas supplies actual transition data but does not yet prove that all
spans compose without monodromy, that ambient distances remain unchanged in
every alternate chart, or that a Euclidean realization is preserved.  Those
are the separate Work 2077--2078 questions.

Evidence: [atlas certificate](evidence/Pipe-multicluster-transition-atlas-v1.json).
