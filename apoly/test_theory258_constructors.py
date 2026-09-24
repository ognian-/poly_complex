"""Independent finite output equations, native data and malformed neighbours."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import json
import unittest

from theory258_constructors import construct, constructor_packet, native_inputs, rational_fold_retraction


def complex_(ranks, boundaries, coefficient="Q"):
    return {"ranks":ranks,"boundaries":boundaries,"coefficient":coefficient}


def multiply(a,b,rows,inner,cols):
    return [[sum((Q(a[i][k])*Q(b[k][j]) for k in range(inner)),Q(0))
             for j in range(cols)] for i in range(rows)]


class ConstructorTests(unittest.TestCase):
    def check_fold_sdr(self,payload,result):
        self.assertEqual(result["status"],"constructed")
        sr,tr=payload["source"]["ranks"],payload["target"]["ranks"]
        for d,n in enumerate(sr):
            q,s,h=result["projection"][d],result["section"][d],result["homotopy"][d]
            self.assertEqual(multiply(q,s,tr[d],n,tr[d]),
                             [[int(i==j) for j in range(tr[d])] for i in range(tr[d])])
            sq=multiply(s,q,n,tr[d],n)
            dh=([[Q(0)]*n for _ in range(n)] if d+1==len(sr) else
                multiply(payload["source"]["boundaries"][d],h,n,sr[d+1],n))
            hd=([[Q(0)]*n for _ in range(n)] if d==0 else
                multiply(result["homotopy"][d-1],payload["source"]["boundaries"][d-1],n,sr[d-1],n))
            self.assertEqual([[Q(i==j)-sq[i][j] for j in range(n)] for i in range(n)],
                             [[dh[i][j]+hd[i][j] for j in range(n)] for i in range(n)])
            if d:
                self.assertEqual(multiply(payload["source"]["boundaries"][d-1],s,sr[d-1],n,tr[d]),
                                 multiply(result["section"][d-1],payload["target"]["boundaries"][d-1],sr[d-1],tr[d-1],tr[d]))

    def check_sdr(self, payload, result):
        self.assertEqual(result["status"],"constructed")
        ranks, betti = payload["ranks"], result["homology_ranks"]
        for d,n in enumerate(ranks):
            i,p,h = result["inclusion"][d],result["projection"][d],result["homotopy"][d]
            pi = multiply(p,i,betti[d],n,betti[d])
            self.assertEqual(pi,[[int(j==k) for k in range(betti[d])] for j in range(betti[d])])
            ip = multiply(i,p,n,betti[d],n)
            dh = ([[Q(0)]*n for _ in range(n)] if d+1 == len(ranks) else
                  multiply(payload["boundaries"][d],h,n,ranks[d+1],n))
            hd = ([[Q(0)]*n for _ in range(n)] if d==0 else
                  multiply(result["homotopy"][d-1],payload["boundaries"][d-1],n,ranks[d-1],n))
            self.assertEqual([[Q(j==k)-ip[j][k] for k in range(n)] for j in range(n)],
                             [[dh[j][k]+hd[j][k] for k in range(n)] for j in range(n)])
            self.assertEqual(n,result["boundary_ranks"][d]+betti[d]+result["lift_ranks"][d])

    def test_quotient_constructs_actual_operation(self):
        payload = {"quotient":[i%3 for i in range(6)],"target_size":3,
                   "operation":[[(i+j)%6 for j in range(6)] for i in range(6)]}
        result = construct("quotient_descent",payload)
        self.assertEqual(result["operation"],[[0,1,2],[1,2,0],[2,0,1]])
        self.assertEqual(result["witness_count"],36)
        for row in result["relation"]:
            witnesses = [w for f in row["fibres"] for w in f["witnesses"]]
            self.assertEqual(len(witnesses),4)
            self.assertEqual(len(set(map(tuple,witnesses))),4)

    def test_quotient_all_two_element_tables(self):
        for entries in product(range(2),repeat=4):
            operation=[list(entries[:2]),list(entries[2:])]
            for q,target in (([0,0],1),([0,1],2)):
                r=construct("quotient_descent",{"quotient":q,"target_size":target,"operation":operation})
                self.assertTrue(r["functional_descent"])
                for i,j in product(range(2),repeat=2):
                    self.assertEqual(r["operation"][q[i]][q[j]],q[operation[i][j]])

    def test_relation_keeps_congruence_defect(self):
        row = native_inputs()[0]
        r=construct(row["kind"],row["payload"])
        self.assertFalse(r["functional_descent"])
        self.assertIsNone(r["operation"])
        packet=next(p for p in r["relation"] if p["inputs"]==[1,1])
        self.assertEqual(packet["outputs"],[0,2])
        self.assertEqual(sum(len(f["witnesses"]) for f in packet["fibres"]),4)
        self.assertIsNotNone(r["congruence_defect"])

    def test_quotient_hostiles(self):
        good={"quotient":[0,0,1],"target_size":2,"operation":[[0]*3 for _ in range(3)]}
        mutants=[]
        for key,value in (("target_size",3),("target_size",True),("quotient",[0,0,True]),
                          ("operation",[[0,0],[0,0]]),("operation",[[0,0,3],[0,0,0],[0,0,0]])):
            mutant=deepcopy(good);mutant[key]=value;mutants.append(mutant)
        for payload in mutants:
            self.assertEqual(construct("quotient_descent",payload)["status"],"rejected")

    def test_actual_integral_kernel_boundary(self):
        native=native_inputs()[1]
        r=construct(native["kind"],native["payload"])
        self.assertEqual(r["kernel"],complex_([2,2],[[[-1,0],[0,-1]]],"Z"))
        self.assertEqual(r["inclusion"][0],[[-1,-1],[1,0],[0,1],[0,0]])

    def test_all_star_orientations(self):
        # Genuine signed maps, not unsigned fibre ranks relabeled as signs.
        count=0
        for k in range(1,5):
            target=complex_([2,1],[[[-1],[1]]],"Z")
            for vertex_signs in product((-1,1),repeat=k+1):
                edge_signs=[(-1)**j for j in range(k)]
                boundary=[[-int(i==j)*vertex_signs[i]*edge_signs[j] for j in range(k)] for i in range(k)]
                boundary.append([vertex_signs[k]*edge_signs[j] for j in range(k)])
                payload={"source":complex_([k+1,k],[boundary],"Z"),"target":target,
                         "targets":[[0]*k+[1],[0]*k],"signs":[list(vertex_signs),edge_signs],"coefficient":"Z"}
                result=construct("signed_chain_fold",payload)
                self.assertEqual(result["status"],"constructed")
                kernel=dict(result["kernel"],coefficient="Q")
                sdr=construct("rational_chain_contraction",kernel)
                self.assertEqual(sdr["homology_ranks"],[0,0])
                self.check_sdr(kernel,sdr)
                self.check_fold_sdr(payload,rational_fold_retraction(payload))
                count+=1
        self.assertEqual(count,60)

    def test_fold_chain_square_and_sign_guards(self):
        good=native_inputs()[1]["payload"]
        bad=deepcopy(good);bad["signs"][1][0]=-1
        self.assertIn("does not commute",construct("signed_chain_fold",bad)["reason"])
        for value in (0,2,True,"1"):
            bad=deepcopy(good);bad["signs"][0][0]=value
            self.assertEqual(construct("signed_chain_fold",bad)["status"],"rejected")
        bad=deepcopy(good);bad["targets"][0][-1]=0
        self.assertEqual(construct("signed_chain_fold",bad)["status"],"rejected")
        bad=deepcopy(good);bad["source"]["coefficient"]="Q"
        self.assertEqual(construct("signed_chain_fold",bad)["status"],"rejected")

    def test_kernel_can_have_nonzero_homology(self):
        payload={"source":complex_([2,2],[[[-1,-1],[1,1]]],"Z"),
                 "target":complex_([2,1],[[[-1],[1]]],"Z"),
                 "targets":[[0,1],[0,0]],"signs":[[1,1],[1,1]],"coefficient":"Z"}
        fold=construct("signed_chain_fold",payload)
        self.assertEqual(fold["kernel"],complex_([0,1],[[]],"Z"))
        sdr=construct("rational_chain_contraction",dict(fold["kernel"],coefficient="Q"))
        self.assertEqual(sdr["homology_ranks"],[0,1])

    def test_p1_full_contraction(self):
        row=native_inputs()[2]
        r=construct(row["kind"],row["payload"])
        self.assertEqual(r["homology_ranks"],[1,0,1])
        self.assertEqual(r["homotopy"][0],[["0","-1"]])
        self.check_sdr(row["payload"],r)

    def test_nontrivial_rational_sdr(self):
        examples=[complex_([2,3,1],[[[2,2,0],[-2,-2,0]],[[1],[-1],[0]]]),
                  complex_([1,2,1],[[["2/3","4/3"]],[[-2],[1]]]),
                  complex_([0,2,2,0],[[],[[1,1],[0,1]],[[],[]]]),
                  complex_([2,0,3],[[[],[]],[]]),complex_([0],[])]
        for payload in examples:
            self.check_sdr(payload,construct("rational_chain_contraction",payload))

    def test_rationalization_does_not_claim_integral_torsion(self):
        payload=complex_([1,1],[[[2]]])
        r=construct("rational_chain_contraction",payload)
        self.assertEqual(r["homology_ranks"],[0,0])
        self.assertEqual(r["homotopy"][0],[["1/2"]])
        self.assertFalse(r["integral_torsion_claim"])
        self.assertEqual(construct("rational_chain_contraction",dict(payload,coefficient="Z"))["status"],"rejected")

    def test_chain_validation(self):
        for payload in (complex_([1,1,1],[[[1]],[[1]]]),complex_([True],[]),
                        complex_([1,1],[[[1.0]]]),complex_([1,1],[[["1/0"]]]),
                        complex_([1,1],[[]]),complex_([1,1],[[[False]]]),
                        complex_([1],[],"F2"),complex_([],[])):
            self.assertEqual(construct("rational_chain_contraction",payload)["status"],"rejected")

    def test_hall_positive_actual_weights(self):
        row=native_inputs()[3]
        r=construct(row["kind"],row["payload"])
        self.assertEqual(r["status"],"constructed")
        self.assertEqual(r["flow_value"],"1")
        for side,name in ((0,"left"),(1,"right")):
            for i,value in enumerate(row["payload"][name]):
                self.assertEqual(sum(Q(w["weight"]) for w in r["weights"] if w["edge"][side]==i),Q(value))

    def test_hall_cut_and_exhaustive_subset_comparison(self):
        case=native_inputs()[4]
        cut=construct(case["kind"],case["payload"])["cut"]
        self.assertEqual(cut,{"subset":[0],"neighbors":[0],"slack":"-1/3","capacity":"2/3"})
        count=0
        for edge_mask in range(16):
            support=[[i,j] for i,j in product(range(2),repeat=2) if edge_mask>>(2*i+j)&1]
            for a,b in product(range(4),repeat=2):
                left,right=[Q(a,3),1-Q(a,3)],[Q(b,3),1-Q(b,3)]
                slacks=[]
                for mask in range(4):
                    subset=[i for i in range(2) if mask>>i&1]
                    neighbors={j for i,j in support if i in subset}
                    slacks.append(sum((right[j] for j in neighbors),Q(0))-sum((left[i] for i in subset),Q(0)))
                r=construct("rational_hall_transport",{"left":list(map(str,left)),"right":list(map(str,right)),"support":support})
                self.assertEqual(r["status"]=="constructed",all(s>=0 for s in slacks))
                if r["status"]=="obstructed":self.assertLess(Q(r["cut"]["slack"]),0)
                count+=1
        self.assertEqual(count,256)

    def test_hall_guard_failures_and_zero_mass(self):
        for payload in ({"left":[-1],"right":[-1],"support":[[0,0]]},
                        {"left":[1],"right":[2],"support":[[0,0]]},
                        {"left":[1],"right":[1],"support":[[0,0],[0,0]]},
                        {"left":[1],"right":[1],"support":[[True,0]]},
                        {"left":[1.0],"right":[1],"support":[[0,0]]}):
            self.assertEqual(construct("rational_hall_transport",payload)["status"],"rejected")
        r=construct("rational_hall_transport",{"left":[],"right":[0],"support":[]})
        self.assertEqual(r["status"],"constructed")

    def test_affine_homogeneous_is_not_affine_solution(self):
        rows=native_inputs()
        positive=construct(rows[5]["kind"],rows[5]["payload"])
        negative=construct(rows[6]["kind"],rows[6]["payload"])
        self.assertEqual(positive["lifts"],[[0],[1]])
        self.assertEqual(negative["kernel"],[[0],[1]])
        self.assertEqual(negative["lifts"],[])
        self.assertEqual(negative["status"],"obstructed")

    def test_affine_product_torsor(self):
        payload={"source_moduli":[4,6],"target_moduli":[2,3],"matrix":[[1,1],[0,1]],
                 "rhs":[1,2],"enumeration_budget":24}
        r=construct("finite_affine_lift",payload)
        self.assertEqual(r["status"],"constructed")
        self.assertEqual(len(r["lifts"]),4)
        self.assertEqual(r["cokernel_order"],1)
        self.assertEqual({tuple(x["lift"]) for x in r["torsor_bijection"]},set(map(tuple,r["lifts"])))
        self.assertTrue(all((x+y)%2==1 and y%3==2 for x,y in r["lifts"]))

    def test_affine_budget_and_well_definedness(self):
        payload={"source_moduli":[4],"target_moduli":[2],"matrix":[[1]],"rhs":[1],"enumeration_budget":3}
        self.assertEqual(construct("finite_affine_lift",payload)["status"],"budget-stop")
        bad=dict(payload,source_moduli=[3])
        self.assertIn("homomorphism",construct("finite_affine_lift",bad)["reason"])
        bad=dict(payload,source_moduli=[True])
        self.assertEqual(construct("finite_affine_lift",bad)["status"],"rejected")
        trivial={"source_moduli":[],"target_moduli":[],"matrix":[],"rhs":[],"enumeration_budget":1}
        self.assertEqual(construct("finite_affine_lift",trivial)["lifts"],[[]])

    def test_packet_composes_actual_output(self):
        packet=constructor_packet()
        composition=packet["composition"]
        self.assertEqual(composition["next_input"],dict(composition["fold_output"]["kernel"],coefficient="Q"))
        self.check_sdr(composition["next_input"],composition["sdr_output"])
        retraction=composition["full_fold_retraction"]
        self.assertNotEqual(retraction["graded_section"],retraction["section"])
        self.assertEqual(retraction["chain_section_error_in_kernel"][1],[["1"],["0"]])
        self.check_fold_sdr(composition["input"],retraction)
        self.assertEqual(packet["native_source_data_cases"],7)
        json.dumps(packet)

    def test_fold_retraction_nonacyclic_obstruction(self):
        payload={"source":complex_([2,2],[[[-1,-1],[1,1]]],"Z"),
                 "target":complex_([2,1],[[[-1],[1]]],"Z"),
                 "targets":[[0,1],[0,0]],"signs":[[1,1],[1,1]],"coefficient":"Z"}
        result=rational_fold_retraction(payload)
        self.assertEqual(result["status"],"obstructed")
        self.assertEqual(result["obstruction"]["nonzero_kernel_homology_ranks"],[0,1])
        bad=deepcopy(payload);bad["signs"][1][0]=-1
        self.assertEqual(rational_fold_retraction(bad)["status"],"rejected")

    def test_fold_retraction_may_require_rational_homotopy(self):
        payload={"source":complex_([2,2],[[[0,-2],[0,2]]],"Z"),
                 "target":complex_([1,1],[[[0]]],"Z"),
                 "targets":[[0,0],[0,0]],"signs":[[1,1],[1,1]],"coefficient":"Z"}
        result=rational_fold_retraction(payload)
        self.check_fold_sdr(payload,result)
        self.assertIn("1/2",[v for row in result["homotopy"][0] for v in row])
        self.assertFalse(result["integral_homotopy_equivalence_claim"])

    def test_no_lookup_promotion_or_generic_receiver(self):
        for kind,payload in (("ChowClass",{}),("solid_cohomology",{}),("P198",{}),
                             ("rational_chain_contraction",{"ranks":[1],"boundaries":[],"coefficient":"Q","same_family":True})):
            result=construct(kind,payload)
            self.assertEqual(result["status"],"rejected")
            self.assertEqual(result["automatic_promotions"],0)


if __name__ == "__main__":
    unittest.main()
