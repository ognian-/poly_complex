# Theory 230 graded DB/Koszul independent report

Role: fresh exact-source reader. The role made no repository edits and had no promotion authority. The main agent reconstructed the finite calculation in `apoly/theory230_db_transgression.py`.

## Exact result

In the even Tate-graded postcohomology square-zero extension

\[
q:E=\bigoplus_pE^{(p)}\longrightarrow A,\qquad M=\ker q,
\]

let

\[
r=\alpha\beta=\mathcal{AJ}(E_C(E_P-E_Q))\in M^{(2)}
\]

be nonzero. In normalized relative Hochschild chains

\[
K_n=\ker\bigl(E\otimes\bar E^{\otimes n}\to
A\otimes\bar A^{\otimes n}\bigr)
\]

the Connes boundary is

\[
B(r)=\omega_r:=1|r,qquad b\omega_r=B\omega_r=0.
\]

The Tate Euler derivation \(D_T(x)=p x\) on \(E^{(p)}\) defines

\[
\Phi(a_0|a_1)=a_0D_T(a_1).
\]

Even commutativity and the Leibniz rule give \(\Phi b=0\) on degree two, whereas

\[
\Phi(\omega_r)=2r\ne0.
\]

Therefore \([\omega_r]\ne0\) in relative \(HH_1\). The first equation for a negative-cyclic lift \(r+ux_2+\cdots\) would be

\[
bx_2=-B(r)=-\omega_r,
\]

which is impossible. Equivalently, relative SBI gives \([r]\notin\operatorname{im}(S:HC_2\to HC_0)\). Conversely \(\omega_r\) itself is a nonzero class in relative \(HN_1\). Thus the native repair is a canonical harmonic transgression, not a degree-zero lift.

The product origin is visible through

\[
b(1|\alpha|\beta)=\alpha|\beta-1|r+\beta|\alpha.
\]

The sourced Guccione deformation retract sends the low-degree block as

\[
r\leftrightarrow r,\qquad (0,r)\leftrightarrow\omega_r,
\]

and its harmonic identities fix every \(B\)-image, hence fix \(\omega_r\).

## Exact hostile controls

- Weight zero makes the Euler detector vanish and therefore does not establish non-boundarity; no converse is claimed.
- On \(E_{\mathrm{odd}}=\Lambda(\theta)\), Koszul rotation fixes \(\theta|\theta\), while parity erasure negates it. The fixed-line projector ranks are respectively one and zero.
- A naive mixed map from \(E\) concentrated in source degree zero is impossible: it would require both \(F(B_{\rm src}r)=0\) and \(B_{\rm tgt}F(r)=\omega_r\ne0\).

## Authority boundary

The Magalhães source supplies the DB path cdga, its contraction, the square-zero extension after postcohomology, and the named nonzero product. It does not supply a dg square-zero quotient of the DB chain model or a source Connes operator. A genuine chain comparison must add a degree-one source companion \(\eta_r\) and prove a Koszul-signed deformation retract. No full DB-chain comparison is claimed.

Source pins:

- `../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex`, SHA-256 `a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c`.
- Guccione--Guccione extracted source SHA-256 `84bf5b167bc97c910f3e9d08299c17265cbf8c59a8b4f002d949febbbbf1b7a1`; archive SHA-256 `6e31f9e79d006857610041841aad739db1c1c0c50724373c21844ebf559c227f`.
- Parent Theory 229 cyclic digest `b84e068a4e132bd689b87fc8ab00fd7ad44abd0d14e0966204bb0fa0b1660826`.

Ranked next inputs: construct a filtered Tate-graded dg or \(C_\infty\) source companion; prove the fully Koszul Guccione retract; then compute the first transferred higher product on explicit DB representatives.
