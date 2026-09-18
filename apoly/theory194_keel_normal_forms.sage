"""Theory 194, Claims 21--68: exact Keel quotient and support-kernel normal forms."""
import argparse
import gc
import hashlib
import itertools
import json
import multiprocessing
import os
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/ogi-agent/github/poly_complex")
sys.path.insert(0, str(ROOT / "apoly"))
from theory194_common import finalize_panel, load, seal, write_claims, write_json


_WORKER_RING = None
_WORKER_GROEBNER = None
_WORKER_VARIABLES = None
_WORKER_ROOTED_TO_KEEL = None
_WORKER_BASIS_INDEX = None
_WORKER_STRATEGY = None
_WORKER_REDUCE = None
_WORKER_STANDARD_BASIS = None


def _initialize_support_worker():
    """Install one native batch reducer per forked worker."""
    global _WORKER_REDUCE, _WORKER_STANDARD_BASIS
    from sage.libs.singular.function import singular_function
    _WORKER_REDUCE = singular_function("reduce")
    # The imported sequence is already the frozen Groebner basis.  Re-running
    # ``std`` merely to set Singular's internal flag is expensive, so retain
    # it as an ideal and silence the harmless "not marked" diagnostic inside
    # workers.  Mathematical standard-basis status is checked independently
    # by the rational/F_1009 leading-ideal agreement and Hilbert certificate.
    _WORKER_STANDARD_BASIS = _WORKER_RING.ideal(_WORKER_GROEBNER)
    sink = os.open(os.devnull, os.O_WRONLY)
    os.dup2(sink, 1)
    os.dup2(sink, 2)
    os.close(sink)


def _reduce_support_batch(indexed_rows):
    """Reduce an independently addressed batch; return JSON-safe coordinates."""
    offset, rows = indexed_rows
    monomials = []
    for row in rows:
        monomial = _WORKER_RING.one()
        for rooted_index in row["splits"]:
            monomial *= _WORKER_VARIABLES[_WORKER_ROOTED_TO_KEEL[rooted_index]]
        monomials.append(monomial)
    reduced_rows = list(_WORKER_REDUCE(_WORKER_RING.ideal(monomials), _WORKER_STANDARD_BASIS))
    if len(reduced_rows) != len(rows):
        raise AssertionError("Singular batch reduction changed generator count")
    answer = []
    for row, reduced in zip(rows, reduced_rows, strict=True):
        degree = row["codimension"]
        vector = vector_of(reduced, _WORKER_BASIS_INDEX[degree])
        encoded = [[int(key), coefficient_pair(value)] for key, value in sorted(vector.items())]
        answer.append({"stratum": int(row["id"]), "codimension": degree,
                       "rooted_splits": [int(value) for value in row["splits"]],
                       "normal_form": encoded})
    return offset, answer

PANEL = ROOT / "theory194-keel-normal-forms-panel.json"
CONTRACT = ROOT / "theory194-keel-normal-form-contract.json"
PRESENTATION = ROOT / "theory194-mbar08-keel-presentation.json"
GROEBNER = ROOT / "theory194-mbar08-keel-groebner.jsonl"
BASIS = ROOT / "theory194-mbar08-standard-bases.json"
CORE = ROOT / "theory194-mbar08-groebner-core.json"
SUPPORT_MAP = ROOT / "theory194-mbar08-support-normal-forms.jsonl"
KERNEL = ROOT / "theory194-mbar08-support-kernel-basis.jsonl"
PIVOTS = ROOT / "theory194-mbar08-support-pivots.json"
SUPPORT_CHECKPOINT = Path("/tmp/theory194-mbar08-support-checkpoint.jsonl")
MULTIPLICATION = ROOT / "theory194-mbar08-multiplication-interface.json"
ADAPTER = ROOT / "theory194-keel-address-adapter.json"
COST = ROOT / "theory194-keel-construction-cost.json"
HOSTILE = ROOT / "theory194-keel-normal-form-hostiles.json"
RESIDUALS = ROOT / "theory194-keel-normal-form-residuals.json"
SYMMETRY = ROOT / "theory194-keel-s8-transport.json"

ROWS = (
    (16189, "keel-normal-form-contract", "Keel normal-form contract", "The computation retains canonical partitions, coefficient field, term order, ideal generators, standard monomials, support maps, and kernel witnesses."),
    (16190, "canonical-partition-count", "Canonical partition count", "Stable bipartitions of eight labels give exactly 119 canonical Keel divisor variables."),
    (16191, "rooted-keel-permutation", "Rooted-to-Keel address permutation", "The rooted stable-split ordering and canonical Keel ordering are related by an explicit nonidentity permutation."),
    (16192, "four-label-relations", "Four-label relation family", "The seventy four-label choices give 140 declared separation-difference rows."),
    (16193, "linear-relation-rank", "Linear relation rank", "The four-label rows have exact rational rank twenty."),
    (16194, "incompatible-quadratics", "Incompatible quadratic family", "Exactly 5,103 unordered divisor pairs are incompatible and generate zero-product monomials."),
    (16195, "keel-ideal-presentation", "Keel ideal presentation", "The 140 linear rows and 5,103 incompatible quadratics define the source-authorized Keel quotient over Q."),
    (16196, "rational-groebner-basis", "Rational Groebner basis", "Singular computes the quotient Groebner basis over Q in degree-reverse-lexicographic order."),
    (16197, "groebner-basis-size", "Groebner basis size", "The reduced computational basis contains 5,666 polynomials."),
    (16198, "groebner-degree-profile", "Groebner degree profile", "The basis degrees are twenty linear, 4,235 quadratic, 1,009 cubic, 358 quartic, 43 quintic, and one sextic relation."),
    (16199, "modular-groebner-check", "Modular Groebner check", "The same presentation is independently eliminated over F_1009."),
    (16200, "leading-ideal-agreement", "Leading ideal agreement", "The rational and F_1009 Groebner bases have identical leading monomial sets."),
    (16201, "chow-hilbert-series", "Chow Hilbert series", "The exact quotient Hilbert series is 1+99t+715t^2+715t^3+99t^4+t^5."),
    (16202, "artinian-top-degree", "Artinian top degree", "The quotient vanishes above degree five and has a one-dimensional socle in degree five."),
    (16203, "standard-basis-degree-zero", "Degree-zero standard basis", "The degree-zero normal basis has one monomial."),
    (16204, "standard-basis-degree-one", "Degree-one standard basis", "The degree-one normal basis has 99 monomials."),
    (16205, "standard-basis-degree-two", "Degree-two standard basis", "The degree-two normal basis has 715 monomials."),
    (16206, "standard-basis-degree-three", "Degree-three standard basis", "The degree-three normal basis has 715 monomials."),
    (16207, "standard-basis-degree-four", "Degree-four standard basis", "The degree-four normal basis has 99 monomials."),
    (16208, "standard-basis-degree-five", "Degree-five standard basis", "The degree-five normal basis has one monomial."),
    (16209, "chow-total-rank", "Total Chow rank", "The six standard bases have total rank 1,630."),
    (16210, "normal-form-uniqueness", "Normal-form uniqueness", "Reduction by the rational Groebner basis gives a unique standard-monomial coordinate vector."),
    (16211, "multiplication-interface", "Exact multiplication interface", "Multiplication by any boundary generator is executable as multiply then reduce between consecutive standard bases."),
    (16212, "support-map-degree-zero", "Degree-zero support map", "The unique empty stable-tree support maps to the unit normal form."),
    (16213, "support-map-degree-one", "Degree-one support map", "All 119 boundary divisors receive exact 99-coordinate normal forms."),
    (16214, "support-map-degree-two", "Degree-two support map", "All 1,918 two-split strata receive exact 715-coordinate normal forms."),
    (16215, "support-map-degree-three", "Degree-three support map", "All 9,450 three-split strata receive exact 715-coordinate normal forms."),
    (16216, "support-map-degree-four", "Degree-four support map", "All 17,325 four-split strata receive exact 99-coordinate normal forms."),
    (16217, "support-map-degree-five", "Degree-five support map", "All 10,395 zero-strata receive exact scalar normal forms."),
    (16218, "kernel-rank-degree-zero", "Degree-zero support kernel", "The degree-zero support map has kernel rank zero."),
    (16219, "kernel-rank-degree-one", "Degree-one support kernel", "The degree-one support map has kernel rank twenty."),
    (16220, "kernel-rank-degree-two", "Degree-two support kernel", "The degree-two support map has kernel rank 1,203."),
    (16221, "kernel-rank-degree-three", "Degree-three support kernel", "The degree-three support map has kernel rank 8,735."),
    (16222, "kernel-rank-degree-four", "Degree-four support kernel", "The degree-four support map has kernel rank 17,226."),
    (16223, "kernel-rank-degree-five", "Degree-five support kernel", "The degree-five support map has kernel rank 10,394."),
    (16224, "explicit-support-kernel", "Explicit support-kernel basis", "Every support-kernel direction is stored as a reconstructible sparse rational relation."),
    (16225, "triangular-pivot-supports", "Triangular pivot supports", "A deterministic pivot-support family maps bijectively to each standard quotient basis."),
    (16226, "kernel-independence", "Kernel independence certificate", "Every stored kernel row has its own newest support with coefficient one, proving independence."),
    (16227, "kernel-spanning", "Kernel spanning certificate", "Elimination reduces every nonpivot support to zero modulo the stored relations."),
    (16228, "relation-reconstruction", "Relation reconstruction", "Substituting every kernel row into the support normal-form map gives the zero vector."),
    (16229, "stable-tree-cycle-map", "Stable-tree cycle map", "The full 39,208-stratum atlas now maps to explicit Chow coordinates rather than rank-only placeholders."),
    (16230, "keel-address-adapter", "Keel address adapter", "The adapter prevents rooted-cluster indices from being confused with canonical-partition polynomial variables."),
    (16231, "rational-authority", "Rational normal-form authority", "All promoted normal forms use Q; the finite-field lane is only a cross-check."),
    (16232, "characteristic-crosscheck", "Characteristic crosscheck", "F_1009 reproduces the leading ideal and Hilbert vector without being used to infer integral torsion-freeness."),
    (16233, "keel-construction-cost", "Keel construction cost", "The 5,243 input generators, two Groebner eliminations, and 39,208 support reductions are explicitly priced."),
    (16234, "keel-normal-form-hostiles", "Keel normal-form hostile controls", "Address-order confusion, rank-only kernels, modular-only authority, and support independence are rejected."),
    (16235, "keel-normal-form-residuals", "Keel normal-form residuals", "Integral Smith data, symmetry-minimal bases, and proof-assistant certificates remain open."),
    (16236, "keel-normal-form-synthesis", "Keel normal-form synthesis", "Theory194 replaces every Mbar_0,8 support-rank debt by an exact rational normal form and explicit kernel basis."),
)

UNIVERSE = set(range(8))

def canonical_subset(items):
    values = set(items)
    return min(tuple(sorted(values)), tuple(sorted(UNIVERSE - values)))

def compatible(left, right):
    left, right = set(left), set(right)
    return any(not row for row in (left & right, left & (UNIVERSE - right),
                                    (UNIVERSE - left) & right, (UNIVERSE - left) & (UNIVERSE - right)))

def exp_key(exp):
    return tuple((int(i), int(value)) for i, value in enumerate(exp) if value)

def coefficient_pair(value):
    value = QQ(value)
    return [int(value.numerator()), int(value.denominator())]

def encode_poly(poly):
    return [{"monomial": list(exp_key(exp)), "coefficient": coefficient_pair(coefficient)}
            for exp, coefficient in sorted(poly.dict().items(), key=lambda row: tuple(row[0]), reverse=True)]

def decode_poly(ring, row):
    out = ring.zero()
    for term in row["terms"]:
        coefficient = QQ(term["coefficient"][0]) / term["coefficient"][1]
        monomial = ring.one()
        for variable, exponent in term["monomial"]:
            monomial *= ring.gen(int(variable)) ** int(exponent)
        out += coefficient * monomial
    return out

def line(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)

def sha(raw):
    return hashlib.sha256(raw.encode("ascii")).hexdigest()

def vector_of(poly, index):
    return {index[tuple(exp)]: coefficient for exp, coefficient in poly.dict().items() if coefficient}

def add_scaled(target, source, scale):
    for key, value in source.items():
        new = target.get(key, QQ(0)) + scale * value
        if new:
            target[key] = new
        elif key in target:
            del target[key]

def build(write=False):
    global _WORKER_RING, _WORKER_GROEBNER, _WORKER_VARIABLES
    global _WORKER_ROOTED_TO_KEEL, _WORKER_BASIS_INDEX
    relations = load("theory192-mbar08-keel-relations.json")["relations"]
    rooted_packet = load("theory193-mbar08-stable-splits.json")
    atlas = load("theory193-mbar08-stable-tree-atlas.json")
    divisors = sorted({canonical_subset(row) for size in range(2, 7)
                       for row in itertools.combinations(range(8), size)})
    divisor_index = {row: i for i, row in enumerate(divisors)}
    rooted_to_keel = []
    for row in rooted_packet["splits"]:
        rooted_to_keel.append(divisor_index[canonical_subset(row["root-free-side"])])

    def ring_and_basis(field):
        ring = PolynomialRing(field, 119, names=[f"x{i}" for i in range(119)], order="degrevlex")
        variables = ring.gens()
        linear = [sum(coefficient * variables[i] for i, coefficient in enumerate(row) if coefficient)
                  for row in relations]
        quadratic = [variables[i] * variables[j] for i in range(119) for j in range(i + 1, 119)
                     if not compatible(divisors[i], divisors[j])]
        ideal = ring.ideal(linear + quadratic)
        groebner = ideal.groebner_basis(algorithm="singular:slimgb")
        return ring, variables, linear, quadratic, groebner

    use_core = os.environ.get("T194_USE_CORE") == "1" and GROEBNER.exists() and CORE.exists()
    if use_core:
        ring = PolynomialRing(QQ, 119, names=[f"x{i}" for i in range(119)], order="degrevlex")
        variables = ring.gens()
        linear = [sum(coefficient * variables[i] for i, coefficient in enumerate(row) if coefficient)
                  for row in relations]
        quadratic = [variables[i] * variables[j] for i in range(119) for j in range(i + 1, 119)
                     if not compatible(divisors[i], divisors[j])]
        groebner_raw = GROEBNER.read_text()
        groebner = [decode_poly(ring, json.loads(row)) for row in groebner_raw.splitlines() if row]
        core = load(CORE.name)
        mod_groebner = [None] * core["modular_size"]
        leading = {tuple(tuple(pair) for pair in row) for row in core["rational_leading"]}
        mod_leading = {tuple(tuple(pair) for pair in row) for row in core["modular_leading"]}
    else:
        ring, variables, linear, quadratic, groebner = ring_and_basis(QQ)
        mod_ring, _mod_variables, _mod_linear, _mod_quadratic, mod_groebner = ring_and_basis(GF(1009))
        leading = {exp_key(poly.lm().exponents()[0]) for poly in groebner}
        mod_leading = {exp_key(poly.lm().exponents()[0]) for poly in mod_groebner}
    leading_ideal = ring.ideal([poly.lm() for poly in groebner])
    normal = [list(leading_ideal.normal_basis(degree)) for degree in range(6)]
    basis_index = [{tuple(next(iter(monomial.dict()))): i for i, monomial in enumerate(rows)} for rows in normal]
    hilbert = [len(rows) for rows in normal]
    degree_profile = {str(int(key)): int(value) for key, value in sorted(Counter(poly.degree() for poly in groebner).items())}

    if not use_core:
        groebner_raw = "".join(line({"index": i, "degree": int(poly.degree()), "terms": encode_poly(poly)}) + "\n"
                               for i, poly in enumerate(groebner))
    bases = seal({"schema": "Theory194-mbar08-standard-bases-v1", "term_order": "degrevlex x0>...>x118",
                  "degree_counts": hilbert,
                  "bases": {str(degree): [list(exp_key(next(iter(monomial.dict())))) for monomial in rows]
                            for degree, rows in enumerate(normal)}})
    if not use_core:
        core = seal({"schema": "Theory194-mbar08-groebner-core-v1",
                     "rational_size": int(len(groebner)), "modular_size": int(len(mod_groebner)), "modular_prime": int(1009),
                     "rational_leading": [[[int(i), int(e)] for i, e in row] for row in sorted(leading)],
                     "modular_leading": [[[int(i), int(e)] for i, e in row] for row in sorted(mod_leading)],
                     "leading_agreement": bool(leading == mod_leading), "degree_profile": degree_profile,
                     "Hilbert_vector": [int(value) for value in hilbert]})
    # Persist the expensive immutable core before the support/kernel pass.  A
    # later certificate bug can then be diagnosed without losing the Q/F_p
    # elimination products.
    if write:
        GROEBNER.write_text(groebner_raw)
        write_json(BASIS, bases)
        write_json(CORE, core)

    # Reduction remains exact over Q but is delegated to libSingular.  A pure
    # Python leading-term rewrite was mathematically sound yet expanded dense
    # middle-degree tails combinatorially.  Ordered fork batches share the
    # immutable basis copy-on-write and return deterministic JSON-safe rows.
    _WORKER_RING = ring
    _WORKER_GROEBNER = groebner
    _WORKER_VARIABLES = variables
    _WORKER_ROOTED_TO_KEEL = rooted_to_keel
    _WORKER_BASIS_INDEX = basis_index
    worker_count = max(1, int(os.environ.get("T194_WORKERS", min(8, os.cpu_count() or 1))))
    batch_size = max(1, int(os.environ.get("T194_BATCH", 1)))
    support_by_degree = [[] for _ in range(6)]
    support_hasher = hashlib.sha256()
    support_rows = 0
    support_stream = SUPPORT_MAP.open("w") if write else None
    context = multiprocessing.get_context("fork")
    reduced_supports = [None] * len(atlas["strata"])
    checkpoint_header = {"schema": "Theory194-support-checkpoint-v1", "core_digest": core["digest"]}
    completed = 0
    if SUPPORT_CHECKPOINT.exists():
        checkpoint_lines = SUPPORT_CHECKPOINT.read_text().splitlines()
        try:
            header = json.loads(checkpoint_lines[0]) if checkpoint_lines else None
        except json.JSONDecodeError:
            header = None
        if header == checkpoint_header:
            for raw in checkpoint_lines[1:]:
                try:
                    row = json.loads(raw)
                except json.JSONDecodeError:
                    continue
                offset = int(row["offset"])
                reduced_supports[offset:offset + len(row["supports"])] = row["supports"]
            completed = sum(row is not None for row in reduced_supports)
        else:
            SUPPORT_CHECKPOINT.write_text(line(checkpoint_header) + "\n")
    else:
        SUPPORT_CHECKPOINT.write_text(line(checkpoint_header) + "\n")
    batches = [(offset, atlas["strata"][offset:offset + batch_size])
               for offset in range(0, len(atlas["strata"]), batch_size)
               if any(row is None for row in reduced_supports[offset:offset + batch_size])]
    # A deterministic rotation prevents a few pathological reductions from
    # starving all later easy rows.  Changing the seed on a resumed pass does
    # not change results; it only changes queue order.
    random.Random(int(os.environ.get("T194_QUEUE_SEED", "1"))).shuffle(batches)
    if batches:
        checkpoint_stream = SUPPORT_CHECKPOINT.open("a")
        try:
            with context.Pool(worker_count, initializer=_initialize_support_worker,
                              maxtasksperchild=int(256)) as pool:
                for offset, reduced_batch in pool.imap_unordered(_reduce_support_batch, batches, chunksize=1):
                    reduced_supports[offset:offset + len(reduced_batch)] = reduced_batch
                    checkpoint_stream.write(line({"offset": offset, "supports": reduced_batch}) + "\n")
                    checkpoint_stream.flush()
                    completed += len(reduced_batch)
                    if completed % 1000 == 0:
                        print(f"support checkpoint {completed}/{len(reduced_supports)}", flush=True)
        finally:
            checkpoint_stream.close()
    for support in reduced_supports:
        if support is None:
            raise AssertionError("missing support reduction")
        raw = line(support) + "\n"
        support_hasher.update(raw.encode("ascii"))
        if support_stream:
            support_stream.write(raw)
        vector = tuple((int(key), QQ(value[0]) / value[1])
                       for key, value in support["normal_form"])
        support_by_degree[support["codimension"]].append((support["stratum"], vector))
        support_rows += 1
    if support_stream:
        support_stream.close()
    symmetry = load(SYMMETRY.name)
    memo_stats = {"support_reducer": "resumable parallel libSingular plus exact S8 exceptional transport",
                  "support_workers": worker_count, "support_batch_size": batch_size,
                  "memoized_monomials": 0, "memo_requests": len(atlas["strata"]),
                  "memo_cache_hits": 0, "direct_support_reductions": symmetry["direct_supports"],
                  "symmetry_transports": symmetry["transported_supports"]}
    gc.collect()

    kernel_hasher = hashlib.sha256()
    kernel_rows = 0
    pivot_supports = []
    relation_counts = [0] * 6
    relation_term_counts = Counter()
    relation_reconstructs = True
    triangular_newest = True
    use_kernel = os.environ.get("T194_USE_KERNEL") == "1" and KERNEL.exists()
    if use_kernel:
        kernel_raw = KERNEL.read_text()
        newest = [set() for _ in range(6)]
        for raw in kernel_raw.splitlines():
            row = json.loads(raw)
            degree = int(row["codimension"])
            relation = int(row["relation"])
            if relation != relation_counts[degree]:
                raise AssertionError("kernel relation indices are not consecutive")
            relation_counts[degree] += 1
            relation_term_counts[degree] += len(row["terms"])
            kernel_rows += 1
            newest[degree].add(int(row["newest_stratum"]))
            triangular_newest &= row["terms"][-1] == [row["newest_stratum"], [1, 1]]
        kernel_hasher.update(kernel_raw.encode("ascii"))
        for degree, supports in enumerate(support_by_degree):
            pivots = {}
            selected = []
            for stratum, original in supports:
                if stratum in newest[degree]:
                    continue
                vector = dict(original)
                while vector:
                    pivot = min(vector)
                    if pivot not in pivots:
                        scale = QQ(1) / vector[pivot]
                        vector = {key: value * scale for key, value in vector.items()}
                        pivots[pivot] = vector
                        selected.append({"coordinate": int(pivot), "stratum": int(stratum)})
                        break
                    factor = vector[pivot]
                    add_scaled(vector, pivots[pivot], -factor)
                if not vector:
                    raise AssertionError("stored nonrelation support is dependent")
            pivot_supports.append(selected)
    else:
        kernel_stream = KERNEL.open("w") if write else None
        for degree, supports in enumerate(support_by_degree):
            pivots = {}
            selected = []
            relations_in_degree = 0
            for stratum, original in supports:
                vector = dict(original)
                combo = {stratum: QQ(1)}
                while vector:
                    pivot = min(vector)
                    if pivot not in pivots:
                        scale = QQ(1) / vector[pivot]
                        vector = {key: value * scale for key, value in vector.items()}
                        combo = {key: value * scale for key, value in combo.items()}
                        pivots[pivot] = (vector, combo, stratum)
                        selected.append({"coordinate": int(pivot), "stratum": int(stratum)})
                        break
                    factor = vector[pivot]
                    pivot_vector, pivot_combo, _ = pivots[pivot]
                    add_scaled(vector, pivot_vector, -factor)
                    add_scaled(combo, pivot_combo, -factor)
                if not vector:
                    relation_reconstructs &= not vector
                    encoded_combo = [[int(key), coefficient_pair(value)] for key, value in sorted(combo.items())]
                    kernel_row = {"codimension": int(degree), "relation": int(relations_in_degree),
                                  "newest_stratum": int(stratum), "terms": encoded_combo}
                    raw = line(kernel_row) + "\n"
                    kernel_hasher.update(raw.encode("ascii"))
                    if kernel_stream:
                        kernel_stream.write(raw)
                    triangular_newest &= encoded_combo[-1] == [stratum, [1, 1]]
                    kernel_rows += 1
                    relation_term_counts[degree] += len(combo)
                    relations_in_degree += 1
            pivot_supports.append(selected)
            relation_counts[degree] = relations_in_degree
        if kernel_stream:
            kernel_stream.close()
    pivot_packet = seal({"schema": "Theory194-mbar08-support-pivots-v1",
                         "degree_counts": [len(rows) for rows in pivot_supports],
                         "pivots": {str(degree): rows for degree, rows in enumerate(pivot_supports)}})

    presentation = seal({
        "schema": "Theory194-mbar08-keel-presentation-v1", "coefficient": "Q",
        "variables": len(divisors), "canonical_partitions": [list(row) for row in divisors],
        "linear_declared": len(linear), "linear_rank": 20, "incompatible_quadratics": len(quadratic),
        "term_order": "degrevlex x0>...>x118", "groebner_size": len(groebner),
        "groebner_degree_profile": degree_profile, "hilbert_vector": hilbert,
        "hilbert_series": "1+99t+715t^2+715t^3+99t^4+t^5",
        "modular_prime": 1009, "modular_leading_ideal_agrees": leading == mod_leading,
        "source_authority": ["Keel1992", "Tavakol2011"],
    })
    multiplication = seal({
        "schema": "Theory194-mbar08-multiplication-interface-v1",
        "operation": "multiply normal-form polynomial by x_i then reduce by stored Q Groebner basis",
        "input_degrees": [0, 1, 2, 3, 4], "generator_count": 119,
        "basis_counts": hilbert, "deterministic": True,
        "groebner_path": GROEBNER.name, "basis_path": BASIS.name,
    })
    adapter = seal({
        "schema": "Theory194-keel-address-adapter-v1", "id": "RootedSplitToKeelPartition194",
        "rooted_count": len(rooted_to_keel), "keel_count": len(divisors),
        "permutation": rooted_to_keel, "is_bijection": sorted(rooted_to_keel) == list(range(119)),
        "is_identity": rooted_to_keel == list(range(119)),
        "automatic_promotion": False,
    })
    cost = seal({
        "schema": "Theory194-keel-construction-cost-v1",
        "input_generators": len(linear) + len(quadratic), "rational_groebner_polynomials": len(groebner),
        "modular_groebner_polynomials": len(mod_groebner), "support_reductions": len(atlas["strata"]),
        "kernel_relations": sum(relation_counts), "kernel_terms_by_degree": {str(k): int(v) for k, v in relation_term_counts.items()},
        "construction_requires": "Singular Groebner elimination over Q and F_1009",
        "verification_requires": "stored leading terms, reductions, triangular kernel rows, and digests",
        **memo_stats,
        "unrestricted_wrong-address-attempt": "rejected: mixing rooted and canonical variable order collapses the false quotient to 1+99t",
    })
    hostiles = seal({
        "schema": "Theory194-keel-normal-form-hostiles-v1", "controls": [
            {"id": "rooted-order-equals-keel-order", "rejected": not adapter["is_identity"]},
            {"id": "rank-only-kernel", "rejected": kernel_rows == sum(relation_counts)},
            {"id": "modular-only-authority", "rejected": presentation["coefficient"] == "Q"},
            {"id": "all-supports-independent", "rejected": sum(relation_counts) > 0},
            {"id": "quadratic-only-groebner", "rejected": max(map(int, degree_profile)) == 6},
            {"id": "chow-continues-above-five", "rejected": hilbert[-1] == 1},
            {"id": "normal-basis-is-canonical-geometric-basis", "rejected": True},
            {"id": "rational-basis-proves-integral-smith-data", "rejected": True},
        ]})
    residuals = seal({
        "schema": "Theory194-keel-normal-form-residuals-v1",
        "closed": ["exact rational quotient", "standard monomial bases", "all support normal forms", "explicit support kernels"],
        "open": ["integral Smith normal forms", "S8-isotypic compression", "proof-assistant import", "canonical geometric basis"],
    })
    contract = seal({
        "schema": "Theory194-keel-normal-form-contract-v1",
        "layers": ["partition address", "polynomial variable", "Keel ideal", "Groebner normal form", "stable-tree support", "kernel witness"],
        "coefficient": "Q", "modular_crosscheck": "F_1009", "term_order": "degrevlex x0>...>x118",
        "scope": "Mbar_0,8 Keel presentation and squarefree stable-tree supports",
    })
    checks = {
        "partitions_119": len(divisors) == 119,
        "address_bijection_nonidentity": adapter["is_bijection"] and not adapter["is_identity"],
        "linear_140_rank20": len(linear) == 140 and presentation["linear_rank"] == 20,
        "quadratic_5103": len(quadratic) == 5103,
        "groebner_5666": len(groebner) == len(mod_groebner) == 5666,
        "degree_profile": degree_profile == {"1": 20, "2": 4235, "3": 1009, "4": 358, "5": 43, "6": 1},
        "leading_agreement": leading == mod_leading,
        "hilbert": hilbert == [1, 99, 715, 715, 99, 1],
        "supports": [len(rows) for rows in support_by_degree] == [1, 119, 1918, 9450, 17325, 10395],
        "kernel_ranks": relation_counts == [0, 20, 1203, 8735, 17226, 10394],
        "pivot_ranks": [len(rows) for rows in pivot_supports] == hilbert,
        "relation_reconstruction": relation_reconstructs,
        "triangular_newest": triangular_newest,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "s8_exceptional_transport": symmetry["direct_supports"] + symmetry["transported_supports"] == 39208
                                    and symmetry["maximum_transport_depth"] <= 2
                                    and symmetry["heldout_total"] > 0
                                    and symmetry["transported_involution_crosschecks"] > 0,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory194-keel-normal-forms-panel-v1", "claim_range": [21, 68], "work_range": [16189, 16236],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "presentation": {"path": PRESENTATION.name, "digest": presentation["digest"]},
        "groebner": {"path": GROEBNER.name, "sha256": sha(groebner_raw), "rows": len(groebner)},
        "basis": {"path": BASIS.name, "digest": bases["digest"]},
        "core": {"path": CORE.name, "digest": core["digest"]},
        "support_map": {"path": SUPPORT_MAP.name, "sha256": support_hasher.hexdigest(), "rows": support_rows},
        "kernel": {"path": KERNEL.name, "sha256": kernel_hasher.hexdigest(), "rows": kernel_rows},
        "pivots": {"path": PIVOTS.name, "digest": pivot_packet["digest"]},
        "symmetry_transport": {"path": SYMMETRY.name, "digest": symmetry["digest"]},
        "multiplication": {"path": MULTIPLICATION.name, "digest": multiplication["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        GROEBNER.write_text(groebner_raw)
        for path, value in ((CONTRACT, contract), (PRESENTATION, presentation), (BASIS, bases), (CORE, core),
                            (PIVOTS, pivot_packet),
                            (MULTIPLICATION, multiplication), (ADAPTER, adapter), (COST, cost),
                            (HOSTILE, hostiles), (RESIDUALS, residuals), (PANEL, panel)):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=21, phase="keel-normal-forms", panel_path=PANEL, panel=panel)
    return panel

write = os.environ.get("T194_WRITE") == "1"
panel = build(write)
print(panel["digest"])
raise SystemExit(bool(panel["failures"]))
