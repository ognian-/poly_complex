"""Exact one-sided flag repair; no assertion of faithfulness of realization."""
import sympy as s
from theory307_characters import matrix, encode


def repair(P1, P2, E):
    if E.rows != E.cols or not 1 <= E.rows <= 16 or P1.shape != E.shape or P2.shape != E.shape:
        raise ValueError("one common bounded square carrier required")
    if any(any(x.is_Rational is not True for x in A) for A in (P1, P2, E)):
        raise ValueError("rational matrices required")
    if any(P*P != P for P in (P1, P2, E)):
        raise ValueError("actual cumulative idempotents required")
    if any(E*P != P or P*E != P for P in (P1, P2)):
        raise ValueError("both corner identities required")
    if P2*P1 != P1:
        raise ValueError("one-sided nested-image identity required")
    D1 = P1
    D2 = (E-P1)*P2
    D3 = E-D1-D2
    pieces = [D1, D2, D3]
    Z = s.zeros(E.rows)
    assert all(D*F == (D if i == j else Z) for i, D in enumerate(pieces) for j, F in enumerate(pieces))
    assert sum(pieces, Z) == E
    Q2 = D1+D2
    assert Q2*P2 == P2 and P2*Q2 == Q2
    return pieces


def certificate(payload):
    fields = {"coefficient", "receiver", "P1", "P2", "E"}
    if type(payload) is not dict or set(payload) != fields:
        raise ValueError("exact projector-repair input fields required")
    if payload["coefficient"] != "Q" or payload["receiver"] != "rational-one-sided-projector-flag":
        raise ValueError("wrong coefficient or native receiver")
    P1, P2, E = (matrix(payload[key]) for key in ("P1", "P2", "E"))
    Ds = repair(P1, P2, E)
    raw = P2-P1
    return {"status": "constructed", "pieces": [encode(D) for D in Ds],
            "ranks": [int(D.rank()) for D in Ds], "sum_rank": int(E.rank()),
            "pairwise_orthogonal_idempotents": True, "sum_equals_E": True,
            "repaired_cumulative_has_same_image_as_P2": True,
            "repaired_cumulative_equals_P2": Ds[0]+Ds[1] == P2,
            "raw_difference_idempotent": raw*raw == raw,
            "coefficient": "Q", "automatic_promotions": 0,
            "scope": "literal rational endomorphisms; geometric Chow premises are separate"}


def build_receipt():
    from theory257_adjudication import ROOT, file_sha, install, json_data
    P1 = s.Matrix([[1, 0], [0, 0]])
    P2 = s.Matrix([[1, 2], [0, 0]])
    packet = {"coefficient": "Q", "receiver": "rational-one-sided-projector-flag",
              "P1": encode(P1), "P2": encode(P2), "E": encode(s.eye(2))}
    primitive = certificate(packet)
    canonical = certificate({**packet, "P1": encode(s.diag(1, 0, 0, 0)),
                             "P2": encode(s.diag(1, 1, 1, 0)), "E": encode(s.eye(4))})
    install("theory307-projectors.json", json_data({
        "schema": "Theory307ProjectorRepair-v1", "noncommuting_hostile": primitive,
        "eta_cohomology_model": canonical,
        "implementation": {"path": "apoly/theory307_projectors.py", "sha256": file_sha(ROOT/"apoly/theory307_projectors.py")},
        "authority": "finite exact controls for separately proved ring lemma; not a geometric proof by testing",
        "automatic_promotions": 0,
    }))


if __name__ == "__main__":
    build_receipt()
