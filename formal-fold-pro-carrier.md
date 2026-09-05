# Formal-fold pro-carrier

Status: promoted schema with guarded operations. Date: 2026-09-05.

A formal fold is stored as

\[
\mathfrak F=(A,I;\{K_N\},\{\rho_N\},\alpha;
\mathsf L,\Gamma_{\mathsf L};\nu,\mathcal F;
\mathcal A,\mathsf{prov}),
\tag{1}
\]

where $(A,I)$ is the adic base, $K_N$ are derived behavior flags over
$A/I^{N+1}$, $\rho_N$ are bonding maps, and $\alpha$ records their
compatibility.  The limit mode $\mathsf L$ is ordinary or derived and carries
its actual guards $\Gamma_{\mathsf L}$.  Contact filtration $\nu$, Fitting
tower $\mathcal F$, optional analytic realization $\mathcal A$, and source
provenance remain separate.

Its native operations are:

- truncation, retaining a parented prefix;
- ramified base change with explicit level reindexing;
- levelwise fold under perfect/base-change-exact presentations;
- ordinary limit under completeness, separatedness, and required
  Mittag–Leffler conditions;
- derived limit retaining $\varprojlim^1$;
- analytic realization only with convergence domain and branch data.

Deleting bonding maps, using an ordinary limit without its ML guard, or
declaring a formal tower analytic are rejected by the schema.  The object is
therefore neither one infinite coefficient vector nor an unordered collection
of finite jets.

The schema does not algebraize arbitrary compatible relation submodules and
does not identify adic completion with condensed solidification.

> **Freeze evidence, not ontology.**
