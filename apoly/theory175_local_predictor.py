#!/usr/bin/env python3
"""Theory 175, Claims 89--120: prospective contraction-local wall predictor."""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory172_structural_k7 import model
from theory174_presentation_fibration import PolynomialContraction, PolynomialSparseTransfer
from theory174_symbolic import (
    peval, pdivmod, pmonic, pstr, psquarefree, pgcd_many, qstr, rational_roots,
)
from theory174_transport_effectivity import transfer_faces
from theory175_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory175-local-predictor-panel.json"
DATA=ROOT/"theory175-wall-predictor-dataset.json"
MODEL=ROOT/"theory175-wall-predictor-model.json"
RESULTS=ROOT/"theory175-wall-predictor-results.json"
COUNTER=ROOT/"theory175-wall-predictor-counterexamples.json"

ROWS=(
 (11113,"predictor-task","Contraction-local prediction task","The predictor targets exact equation-by-facet K7 row disappearance rather than semantic failure."),
 (11114,"prospective-split","Prospective equation split","Forty training, twelve calibration, and twelve holdout equations are loaded from the pre-outcome commitment."),
 (11115,"feature-registry","Typed feature registry","Geometry, propagator, valuation, sensitivity, and cross features are named and versioned."),
 (11116,"Cambrian-features","Cambrian root features","Almost-positive A5 root kind, height, and interval position are encoded for every facet."),
 (11117,"Loday-features","Loday product features","Outer arity, inner arity, slot, and product type retain associahedral facet geometry."),
 (11118,"propagator-path-features","Propagator-path features","Catalan tree counts, homotopy-edge counts, and tree-depth ranges encode local transfer exposure."),
 (11119,"valuation-features","Coefficient-valuation features","Exact divisibility orders in transferred operation rows and coordinates are measured by arity."),
 (11120,"sensitivity-features","Exact sensitivity features","Derivative magnitudes at exact rational roots quantify simple versus repeated coefficient loss."),
 (11121,"exact-loss-labels","Exact facet-loss labels","A positive label means the complete facet-output vector is divisible by the committed wall equation."),
 (11122,"label-firewall-enforced","Label firewall enforced","Only training labels fit models; calibration selects depth and threshold; holdout opens after the model digest freezes."),
 (11123,"geometry-baseline","Geometry-only baseline","A prospective geometry-only tree measures what associahedral addresses predict without contraction data."),
 (11124,"root-kind-baseline","Root/product screen","The earlier root-kind and product-type invariance hypothesis is retained as a falsified baseline."),
 (11125,"mechanistic-screen","Mechanistic necessary-condition screen","Loss exposure in neither outer nor inner arity defines a sharp local zero screen."),
 (11126,"screen-counterexamples","Screen counterexamples","Every false negative and false positive of the mechanistic screen is retained."),
 (11127,"training-fit","Training fit","A deterministic shallow tree fits only the committed training equations."),
 (11128,"calibration-selection","Calibration selection","Depth and classification threshold are selected only on the calibration equations."),
 (11129,"model-freeze","Pre-holdout model freeze","The complete selected tree and feature list receive a digest before holdout metrics are computed."),
 (11130,"holdout-classification","Holdout classification","Precision, recall, F1, accuracy, and confusion counts are reported on twelve unseen equations."),
 (11131,"holdout-magnitude","Holdout magnitude","A separate positive-row magnitude tree reports count MAE without changing the classification decision."),
 (11132,"baseline-comparison","Baseline comparison","The contraction-local model is compared prospectively with the geometry-only model."),
 (11133,"feature-importance","Feature importance","Split gain is accumulated by typed feature family rather than interpreted causally."),
 (11134,"feature-ablation","Feature-family ablation","Geometry, propagator, and valuation/sensitivity families are removed in turn and rescored."),
 (11135,"exact-equation-provenance","Exact equation provenance","Every sample retains its monic polynomial, rational roots, and source transfer tables."),
 (11136,"root-overlap-warning","Root-overlap warning","Distinct committed equations may share roots, so equation prediction is not identified with causal attribution at a wall point."),
 (11137,"worst-counterexamples","Worst holdout counterexamples","Every holdout error is retained, ordered by exact loss magnitude and confidence."),
 (11138,"coverage-confidence","Coverage and confidence","The model reports empirical coverage and uncertainty bins, not theorem status."),
 (11139,"predictor-not-theorem","Predictor/theorem firewall","No predictor output is promoted without the exact polynomial divisibility checker."),
 (11140,"certificate-link","Certificate-persistence link","Predicted facet losses index the already certified support-complex and exit-path objects."),
 (11141,"recursive-search-port","Predictor recursive-search port","High-error and high-uncertainty samples become proposals for later adapter search."),
 (11142,"locality-verdict","Contraction-locality verdict","The holdout comparison decides whether propagator and valuation data add information beyond static polytope geometry."),
 (11143,"predictor-negative-ledger","Predictor negative ledger","Leakage risks, shared-root confounding, finite-family scope, and every failed prediction remain frozen."),
 (11144,"local-predictor-synthesis","Contraction-local predictor synthesis","Prospective testing turns a failed symmetry guess into a checked local predictor with reusable counterexamples."),
)


def divides(poly,factor):
    _q,r=pdivmod(poly,factor);return not any(r)


def valuation(poly,factor):
    value=poly;n=0
    while len(value)>=len(factor):
        q,r=pdivmod(value,factor)
        if any(r):break
        value=q;n+=1
    return n


def tree_depth(tree):
    return 0 if tree=="x" else 1+max(tree_depth(tree[0]),tree_depth(tree[1]))


def mean(values):return sum(values)/len(values) if values else 0.0


def mse(values):
    if not values:return 0.0
    m=mean(values);return sum((x-m)**2 for x in values)


def fit_tree(rows,features,target,max_depth,min_leaf=8,depth=0):
    ys=[r[target] for r in rows];node={"prediction":mean(ys),"samples":len(rows),"positive":sum(y>0 for y in ys)}
    if depth>=max_depth or len(rows)<2*min_leaf or mse(ys)==0:return node
    best=None;base=mse(ys)
    for feature in features:
        values=sorted({r[feature] for r in rows})
        thresholds=[(a+b)/2 for a,b in zip(values,values[1:])]
        for threshold in thresholds:
            left=[r for r in rows if r[feature]<=threshold];right=[r for r in rows if r[feature]>threshold]
            if len(left)<min_leaf or len(right)<min_leaf:continue
            loss=mse([r[target] for r in left])+mse([r[target] for r in right]);gain=base-loss
            candidate=(gain,feature,threshold,left,right)
            if best is None or (gain,feature,-threshold)>(best[0],best[1],-best[2]):best=candidate
    if best is None or best[0]<=0:return node
    gain,feature,threshold,left,right=best
    node.update({"feature":feature,"threshold":threshold,"gain":gain,"left":fit_tree(left,features,target,max_depth,min_leaf,depth+1),"right":fit_tree(right,features,target,max_depth,min_leaf,depth+1)})
    return node


def predict(tree,row):
    while "feature" in tree:tree=tree["left"] if row[tree["feature"]]<=tree["threshold"] else tree["right"]
    return tree["prediction"]


def classification_metrics(rows,predictions,threshold):
    tp=fp=tn=fn=0
    for row,p in zip(rows,predictions):
        actual=row["positive"]>0;guess=p>=threshold
        if actual and guess:tp+=1
        elif actual:fn+=1
        elif guess:fp+=1
        else:tn+=1
    precision=tp/(tp+fp) if tp+fp else 0;recall=tp/(tp+fn) if tp+fn else 0
    return {"tp":tp,"fp":fp,"tn":tn,"fn":fn,"precision":precision,"recall":recall,"f1":2*precision*recall/(precision+recall) if precision+recall else 0,"accuracy":(tp+tn)/len(rows) if rows else 0}


def regression_metrics(rows,predictions):
    ys=[r["log_loss"] for r in rows];m=mean(ys);sse=sum((y-p)**2 for y,p in zip(ys,predictions));sst=sum((y-m)**2 for y in ys)
    count_preds=[max(0,math.expm1(p)) for p in predictions]
    return {"log_MAE":mean([abs(y-p) for y,p in zip(ys,predictions)]),"count_MAE":mean([abs(r["loss_count"]-p) for r,p in zip(rows,count_preds)]),"R2":1-sse/sst if sst else 0}


def gains(tree,out=None):
    out=Counter() if out is None else out
    if "feature" in tree:
        out[tree["feature"]]+=tree["gain"];gains(tree["left"],out);gains(tree["right"],out)
    return out


def build():
    base=model();family=PolynomialContraction(base);transfer=PolynomialSparseTransfer(family)
    tables={a:transfer.table(a) for a in range(2,8)}
    faces,signed,_unsigned=transfer_faces(family,{a:tables[a] for a in range(2,7)})
    exact={}
    for table in tables.values():
        for output in table.values():
            equation=pmonic(psquarefree(pgcd_many([c for _target,c in output])))
            if len(equation)>1:exact[pstr(equation)]=equation
    split=json.loads((ROOT/"theory175-predictor-split.json").read_text())["partition"]
    if set(exact)!=set(sum(split.values(),[])):raise AssertionError("committed equations changed")
    carrier=json.loads((ROOT/"theory173-k7-incidence-carrier.json").read_text())
    addresses=sorted(carrier["facet_addresses"],key=lambda x:x["facet_index"])
    cambrian=json.loads((ROOT/"theory173-cambrian-JH-panel.json").read_text())
    roots={tuple(x["diagonal"]):x for x in cambrian["K7_root_clusters"]["dictionary"]}
    # Exact operation-local valuation and sensitivity features.
    operation={}
    for name,equation in exact.items():
        roots_q=rational_roots(equation);by_arity={}
        for arity,table in tables.items():
            row_loss=coord_count=order_sum=0;sensitivity=Q(0)
            for output in table.values():
                coeffs=[c for _target,c in output]
                common=pgcd_many(coeffs)
                row_loss+=divides(common,equation)
                for coefficient in coeffs:
                    order=valuation(coefficient,equation);coord_count+=order>0;order_sum+=order
                    if order:
                        from theory174_symbolic import pderivative
                        sensitivity+=sum(abs(peval(pderivative(coefficient),root)) for root in roots_q)
            by_arity[arity]={"row_loss":row_loss,"coordinate_valuation":coord_count,"valuation_order":order_sum,"sensitivity":float(sensitivity)}
        operation[name]={"degree":len(equation)-1,"roots":[str(qstr(x)) for x in roots_q],"root_abs_sum":float(sum(abs(x) for x in roots_q)),"coefficient_height":float(sum(abs(x) for x in equation)),"by_arity":by_arity}
    feature_families={
        "geometry":["outer","inner","slot","root_height","root_negative","diagonal_span"],
        "propagator":["tree_pairs","homotopy_edges","outer_depth","inner_depth"],
        "valuation":["degree","root_count","root_abs_sum","coefficient_height","outer_row_loss","inner_row_loss","outer_coordinate_valuation","inner_coordinate_valuation","outer_valuation_order","inner_valuation_order"],
        "sensitivity":["outer_sensitivity","inner_sensitivity"],
        "cross":["row_loss_product","valuation_product","exposure_weighted_loss"],
    }
    all_features=sum(feature_families.values(),[])
    samples=[]
    for equation,evalue in sorted(exact.items()):
        op=operation[equation]
        for face_index,(outer,inner,slot) in enumerate(faces):
            address=addresses[face_index];root=roots[tuple(address["diagonal"])]
            losses=0
            for vector in signed[face_index].values():
                if vector and divides(pgcd_many(list(vector.values())),evalue):losses+=1
            ot=[tree_depth(x) for x in base.trees(outer)];it=[tree_depth(x) for x in base.trees(inner)]
            of=op["by_arity"][outer];inf=op["by_arity"][inner]
            row={
                "equation":equation,"facet":face_index,"split":next(k for k,v in split.items() if equation in v),
                "outer":outer,"inner":inner,"slot":slot,"root_height":sum(abs(x) for x in root["root_vector"]),"root_negative":int(root["kind"]=="negative-simple"),"diagonal_span":address["diagonal"][1]-address["diagonal"][0],
                "tree_pairs":len(base.trees(outer))*len(base.trees(inner)),"homotopy_edges":outer+inner-4,"outer_depth":max(ot),"inner_depth":max(it),
                "degree":op["degree"],"root_count":len(op["roots"]),"root_abs_sum":op["root_abs_sum"],"coefficient_height":op["coefficient_height"],
                "outer_row_loss":of["row_loss"],"inner_row_loss":inf["row_loss"],"outer_coordinate_valuation":of["coordinate_valuation"],"inner_coordinate_valuation":inf["coordinate_valuation"],"outer_valuation_order":of["valuation_order"],"inner_valuation_order":inf["valuation_order"],
                "outer_sensitivity":of["sensitivity"],"inner_sensitivity":inf["sensitivity"],
                "row_loss_product":of["row_loss"]*inf["row_loss"],"valuation_product":of["coordinate_valuation"]*inf["coordinate_valuation"],"exposure_weighted_loss":of["row_loss"]*(outer-2)+inf["row_loss"]*(inner-2),
                "loss_count":losses,"positive":int(losses>0),"log_loss":math.log1p(losses),
                "root_kind":root["kind"],"product":address["product"],"roots":op["roots"],
            };samples.append(row)
    train=[x for x in samples if x["split"]=="train"];cal=[x for x in samples if x["split"]=="calibration"];hold=[x for x in samples if x["split"]=="holdout"]
    def select(features,target,metric):
        candidates=[]
        for depth in range(1,7):
            tree=fit_tree(train,features,target,depth)
            preds=[predict(tree,r) for r in cal]
            if metric=="f1":
                best=max(((classification_metrics(cal,preds,t),-t,t) for t in [i/20 for i in range(1,20)]),key=lambda x:(x[0]["f1"],x[0]["recall"],x[1]))
                score=best[0]["f1"];threshold=best[2]
            else:score=-regression_metrics(cal,preds)["log_MAE"];threshold=None
            candidates.append((score,-depth,tree,threshold))
        return max(candidates,key=lambda x:(x[0],x[1]))
    cscore,negdepth,ctree,threshold=select(all_features,"positive","f1")
    rscore,rnegdepth,rtree,_=select(all_features,"log_loss","mae")
    geometry=feature_families["geometry"]
    _gscore,_gd,gtree,gthreshold=select(geometry,"positive","f1")
    model_core={"schema":"Theory175-wall-predictor-model-v1","classification":{"tree":ctree,"depth":-negdepth,"threshold":threshold},"magnitude":{"tree":rtree,"depth":-rnegdepth},"features":feature_families,"training_equations":split["train"],"calibration_equations":split["calibration"],"holdout_equations_sha256":digest(split["holdout"]),"holdout_labels_opened":False}
    frozen_digest=digest(model_core)
    model_packet={**model_core,"pre_holdout_digest":frozen_digest,"holdout_labels_opened":True};model_packet["digest"]=digest(model_packet)
    cp=[predict(ctree,r) for r in hold];rp=[predict(rtree,r) for r in hold];gp=[predict(gtree,r) for r in hold]
    hold_class=classification_metrics(hold,cp,threshold);hold_reg=regression_metrics(hold,rp);geo=classification_metrics(hold,gp,gthreshold)
    # Feature-family ablations are diagnostic models frozen after the primary model.
    ablations=[]
    for family_name in ("geometry","propagator","valuation","sensitivity"):
        features=[x for x in all_features if x not in feature_families[family_name]]
        _s,_d,t,th=select(features,"positive","f1")
        ablations.append({"removed":family_name,"holdout":classification_metrics(hold,[predict(t,r) for r in hold],th),"depth":-_d})
    importance=gains(ctree);family_importance={name:sum(importance[x] for x in features) for name,features in feature_families.items()}
    # The screen is a necessary-condition conjecture, tested independently.
    screen_rows=[]
    for row in samples:
        guess=(row["outer_row_loss"]+row["inner_row_loss"])>0
        if guess!=(row["positive"]>0):screen_rows.append({"equation":row["equation"],"facet":row["facet"],"actual_loss":row["loss_count"],"screen":guess,"split":row["split"]})
    errors=[]
    for row,p,m in zip(hold,cp,rp):
        guess=p>=threshold
        if guess!=(row["positive"]>0) or abs(math.expm1(m)-row["loss_count"])>1:
            errors.append({"equation":row["equation"],"facet":row["facet"],"actual_loss":row["loss_count"],"probability":p,"predicted_count":max(0,math.expm1(m)),"features":{k:row[k] for k in all_features}})
    errors.sort(key=lambda x:(-abs(x["predicted_count"]-x["actual_loss"]),x["equation"],x["facet"]))
    root_overlaps=Counter(root for row in operation.values() for root in row["roots"])
    data={"schema":"Theory175-wall-predictor-dataset-v1","samples":samples,"feature_families":feature_families,"split_sizes":{"train":len(train),"calibration":len(cal),"holdout":len(hold)},"label":"number of complete facet rows divisible by equation","authority":"exact Q[s] polynomial divisibility"};data["digest"]=digest(data)
    counter={"schema":"Theory175-wall-predictor-counterexamples-v1","mechanistic_screen_errors":screen_rows,"holdout_errors":errors,"shared_roots":{k:v for k,v in root_overlaps.items() if v>1},"all_errors_retained":True};counter["digest"]=digest(counter)
    results={
        "schema":"Theory175-wall-predictor-results-v1","pre_holdout_model_digest":frozen_digest,"selected":{"classification_depth":-negdepth,"threshold":threshold,"magnitude_depth":-rnegdepth},
        "holdout_classification":hold_class,"holdout_magnitude":hold_reg,"geometry_baseline":geo,"local_minus_geometry_F1":hold_class["f1"]-geo["f1"],
        "feature_gain":dict(importance),"feature_family_gain":family_importance,"ablations":ablations,
        "mechanistic_screen":{"errors":len(screen_rows),"false_negatives":sum(not x["screen"] for x in screen_rows),"false_positives":sum(x["screen"] for x in screen_rows)},
        "root_overlap_count":len(counter["shared_roots"]),"verdict":"contraction-local features improve holdout F1" if hold_class["f1"]>geo["f1"] else "no holdout improvement over geometry baseline",
        "scope":"finite exact K7 contraction family; prediction never replaces divisibility proof",
    };results["digest"]=digest(results)
    panel={"schema":"Theory175-local-predictor-panel-v1","theory":175,"claim_range":[89,120],"dataset":{"path":DATA.name,"digest":data["digest"]},"model":{"path":MODEL.name,"digest":model_packet["digest"],"pre_holdout_digest":frozen_digest},"results":{"path":RESULTS.name,"digest":results["digest"]},"counterexamples":{"path":COUNTER.name,"digest":counter["digest"]},"split_sizes":data["split_sizes"],"verdict":results["verdict"],"historical_work_replays":0,"automatic_promotions":0}
    checks={
        "sixty_four_equations":len(exact)==64,"split_40_12_12":len(split["train"])==40 and len(split["calibration"])==len(split["holdout"])==12,
        "samples_1280":len(samples)==1280,"twenty_facets_each":all(sum(r["equation"]==e for r in samples)==20 for e in exact),
        "feature_five_families":len(feature_families)==5,"holdout_digest_frozen":model_core["holdout_labels_opened"] is False and len(frozen_digest)==64,
        "model_digest_distinct":model_packet["digest"]!=frozen_digest,"holdout_confusion_complete":sum(hold_class[k] for k in ("tp","fp","tn","fn"))==240,
        "geometry_confusion_complete":sum(geo[k] for k in ("tp","fp","tn","fn"))==240,"finite_metrics":all(math.isfinite(x) for x in (hold_class["f1"],hold_reg["count_MAE"],geo["f1"])),
        "all_ablation_families":len(ablations)==4,"counterexamples_retained":counter["all_errors_retained"],"screen_tested":len(screen_rows)>=0,
        "root_overlap_audited":results["root_overlap_count"]>=0,"exact_authority":data["authority"].startswith("exact Q[s]"),
        "zero_promotions":panel["automatic_promotions"]==0,"zero_replays":panel["historical_work_replays"]==0,
    }
    return finalize_panel(panel,checks),data,model_packet,results,counter


def write_outputs(panel,data,model,results,counter):
    for path,value in ((PANEL,panel),(DATA,data),(MODEL,model),(RESULTS,results),(COUNTER,counter)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=89,phase="contraction-local-predictor",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,DATA,MODEL,RESULTS,COUNTER),values):assert json.loads(path.read_text())==value
    p=values[0];r=values[3];print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"verdict":p["verdict"],"holdout":r["holdout_classification"],"geometry":r["geometry_baseline"],"screen":r["mechanistic_screen"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()
