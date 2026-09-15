#!/usr/bin/env python3
"""Common, conservative search driver over the lazy global relation atlas.

The driver indexes metadata and content-addressed pointers, not semantic
payloads.  It ranks possible routes; it never promotes them.  A caller must
name an external checker for every candidate admitted beyond `proposal`.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
from typing import Iterable

from federated_atlas import FederatedAtlas, pointer_dict


TOKEN = re.compile(r"[A-Za-z0-9]+")
AXES = ("carrier","coefficient","degree","branch","orientation","locality",
        "authority","quantifier")


def words(value) -> set[str]:
    if isinstance(value, (list,tuple,set)):
        return set().union(*(words(x) for x in value)) if value else set()
    if isinstance(value, dict):
        return set().union(*(words(k)|words(v) for k,v in value.items())) if value else set()
    return {x.lower() for x in TOKEN.findall(str(value)) if len(x) > 1}


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),default=str)


def digest(value): return hashlib.sha256(canonical(value).encode()).hexdigest()


@dataclass(frozen=True)
class AtlasSearchQuery:
    name: str
    channels: tuple[tuple[str, ...], ...]
    required_tokens: tuple[str, ...] = ()
    optional_tokens: tuple[str, ...] = ()
    hard_axes: tuple[tuple[str, str], ...] = ()
    relaxable_axes: tuple[str, ...] = ()
    max_axis_debt: int = 0
    max_inputs: int = 3
    hops: int = 1
    top_per_channel: int = 6
    external_checker: str = "unassigned"

    @staticmethod
    def from_dict(row):
        hard=row.get("hard_axes",{})
        hard_items=hard.items() if isinstance(hard,dict) else hard
        return AtlasSearchQuery(
            name=row["name"],
            channels=tuple(tuple(x) for x in row["channels"]),
            required_tokens=tuple(row.get("required_tokens",())),
            optional_tokens=tuple(row.get("optional_tokens",())),
            hard_axes=tuple(sorted(tuple(x) for x in hard_items)),
            relaxable_axes=tuple(row.get("relaxable_axes",())),
            max_axis_debt=int(row.get("max_axis_debt",0)),
            max_inputs=min(3,int(row.get("max_inputs",3))),
            hops=int(row.get("hops",1)),
            top_per_channel=int(row.get("top_per_channel",6)),
            external_checker=row.get("external_checker","unassigned"),
        )


@dataclass
class SearchRecord:
    id: str
    collection: str
    name: str
    lineage: str
    tokens: set[str]
    axes: dict[str,str]
    pointer: dict | None = None
    incidence: tuple[str,...] = ()
    status: str = "unspecified"


class CommonAtlasSearchDriver:
    def __init__(self, root: Path, manifest: str, overlay: Iterable[dict] = ()):
        self.root=Path(root);self.manifest=manifest
        self.atlas=FederatedAtlas(self.root,latest=manifest)
        self.overlay={row["id"]:self._overlay_record(row) for row in overlay}
        self._record_cache={}
        self.payloads_copied=0

    def _overlay_record(self,row):
        fibre=row.get("fiber",{})
        axes={axis:str(fibre.get(axis,row.get(axis,"unspecified"))) for axis in AXES}
        toks=words([row.get("name",""),row.get("lineage",""),row.get("carrier",""),
                    row.get("features",()),row.get("route",()),row.get("guards",()),
                    row.get("observer",""),row.get("kernel","")])
        return SearchRecord(row["id"],row.get("collection","nodes"),row.get("name",row["id"]),
                            str(row.get("lineage","overlay")),toks,axes,None,
                            tuple(row.get("incidence",())),str(row.get("status","unspecified")))

    def record(self,rid):
        if rid in self.overlay:return self.overlay[rid]
        if rid in self._record_cache:return self._record_cache[rid]
        meta=self.atlas.record_meta(rid)
        con=self.atlas.connection
        toks=words([meta.get("name",""),meta.get("lineage",""),meta.get("carrier","")])
        toks.update(x[0].lower() for x in con.execute("SELECT token FROM features WHERE record_id=?",(rid,)))
        for (value,) in con.execute("SELECT token FROM route_steps WHERE record_id=?",(rid,)):
            toks.update(words(value))
        for (value,) in con.execute("SELECT token FROM guards WHERE record_id=?",(rid,)):
            toks.update(words(value))
        incidence=tuple(x[0] for x in con.execute("SELECT target_id FROM incidence WHERE record_id=? ORDER BY position",(rid,)))
        axes={x:str(meta.get(x,"unspecified")) for x in AXES}
        row=SearchRecord(rid,meta["collection"],str(meta.get("name") or rid),
                         str(meta.get("lineage") or ""),toks,axes,
                         pointer_dict(self.atlas.handle(rid)),incidence,str(meta.get("status") or ""))
        self._record_cache[rid]=row
        return row

    def _universe(self, query):
        wanted=words(query.required_tokens+query.optional_tokens+
                     tuple(x for channel in query.channels for x in channel))
        ids=set(self.overlay)
        con=self.atlas.connection
        for token in wanted:
            pattern="%"+token+"%"
            ids.update(x[0] for x in con.execute(
                "SELECT id FROM records WHERE lower(coalesce(name,'')) LIKE ? OR lower(coalesce(lineage,'')) LIKE ? OR lower(coalesce(carrier,'')) LIKE ? LIMIT 128",
                (pattern,pattern,pattern)))
            ids.update(x[0] for x in con.execute("SELECT record_id FROM features WHERE lower(token) LIKE ? LIMIT 128",(pattern,)))
            ids.update(x[0] for x in con.execute("SELECT record_id FROM route_steps WHERE lower(token) LIKE ? LIMIT 128",(pattern,)))
        for channel in query.channels:
            for rid in channel:
                if rid in self.overlay or con.execute("SELECT 1 FROM records WHERE id=?",(rid,)).fetchone():
                    ids.add(rid)
                    if rid not in self.overlay:
                        ids.update(self.atlas.local_chart([rid],hops=query.hops))
        return [self.record(rid) for rid in sorted(ids)]

    @staticmethod
    def _axis_debt(record, query):
        mismatches=[];hard=dict(query.hard_axes)
        for axis,expected in hard.items():
            actual=record.axes.get(axis,"unspecified")
            if expected not in ("*",actual):mismatches.append(axis)
        forbidden=[x for x in mismatches if x not in query.relaxable_axes]
        return mismatches,forbidden

    @staticmethod
    def _token_score(record,query,channel_tokens=()):
        required=words(query.required_tokens);optional=words(query.optional_tokens)
        channel=words(channel_tokens)
        hit_req=len(required&record.tokens);hit_opt=len(optional&record.tokens)
        hit_channel=len(channel&record.tokens)
        return 5*hit_req+2*hit_channel+hit_opt

    def run(self,query:AtlasSearchQuery):
        universe=self._universe(query)
        required=words(query.required_tokens)
        seeds=set(x for channel in query.channels for x in channel)
        singles=[]
        for row in universe:
            debt,forbidden=self._axis_debt(row,query)
            score=self._token_score(row,query)
            missing=sorted(required-row.tokens)
            mode="strict" if not debt else "relaxed"
            admissible=not forbidden and len(debt)<=query.max_axis_debt
            if score or row.id in set(sum((list(c) for c in query.channels),[])):
                singles.append({"ids":[row.id],"mode":mode,"seeded":row.id in seeds,"score":score-len(missing)-2*len(debt),
                    "matched":sorted(required&row.tokens),"missing":missing,"axis_debt":debt,
                    "admissible":admissible,"lineages":[row.lineage],"pointers":[row.pointer] if row.pointer else []})
        singles.sort(key=lambda x:(not x["admissible"],not x["seeded"],-x["score"],x["ids"]))
        channel_rank=[]
        for channel in query.channels:
            cwords=words(channel)
            ranked=[]
            for row in universe:
                score=self._token_score(row,query,channel)
                if row.id in channel:score+=12
                if score:ranked.append((score,row.id))
            ranked.sort(key=lambda x:(-x[0],x[1]))
            channel_rank.append([rid for _,rid in ranked[:query.top_per_channel]])
        combos=[]
        max_inputs=min(query.max_inputs,len(channel_rank))
        for arity in range(2,max_inputs+1):
            for selected_channels in itertools.combinations(range(len(channel_rank)),arity):
                pools=[channel_rank[i] for i in selected_channels]
                for ids in itertools.product(*pools):
                    if len(set(ids))<len(ids):continue
                    rows=[self.record(x) for x in ids]
                    union=set().union(*(x.tokens for x in rows))
                    missing=sorted(required-union)
                    debts=[];forbidden=[]
                    for row in rows:
                        d,f=self._axis_debt(row,query);debts.extend(d);forbidden.extend(f)
                    debts=sorted(set(debts));forbidden=sorted(set(forbidden))
                    cross=len({x.lineage for x in rows})-1
                    score=5*len(required&union)+cross+sum(self._token_score(x,query) for x in rows)//4-len(missing)-2*len(debts)
                    combos.append({"ids":list(ids),"mode":"multi-input","arity":arity,"score":score,
                        "matched":sorted(required&union),"missing":missing,"axis_debt":debts,
                        "admissible":not forbidden and len(debts)<=query.max_axis_debt,
                        "lineages":sorted({x.lineage for x in rows}),
                        "pointers":[x.pointer for x in rows if x.pointer]})
        unique={tuple(x["ids"]):x for x in combos}
        combos=sorted(unique.values(),key=lambda x:(not x["admissible"],len(x["missing"]),-x["score"],x["ids"]))[:24]
        higher=[]
        selected_ids={x for row in singles[:24]+combos for x in row["ids"]}
        for row in universe:
            if row.collection=="higher_cells" and set(row.incidence)&selected_ids:
                higher.append({"id":row.id,"mode":"higher-cell","incidence":list(row.incidence),
                               "matched_incidence":sorted(set(row.incidence)&selected_ids),
                               "pointer":row.pointer,"status":"proposal"})
        result={"query":asdict(query),"strict":[x for x in singles if x["mode"]=="strict" and x["admissible"]][:24],
                "relaxed":[x for x in singles if x["mode"]=="relaxed" and x["admissible"]][:24],
                "multi_input":combos,"higher_cells":higher[:24],
                "rejected":[x for x in singles if not x["admissible"]][:24],
                "external_checker":query.external_checker,"promotion":"forbidden-to-driver",
                "atlas_root":self.atlas.root_digest,"payloads_copied":self.payloads_copied}
        result["digest"]=digest(result)
        return result

    def run_manifest(self,queries):
        rows=[self.run(q if isinstance(q,AtlasSearchQuery) else AtlasSearchQuery.from_dict(q)) for q in queries]
        return {"driver":"common-atlas-search/v1","manifest":self.manifest,
                "atlas_root":self.atlas.root_digest,"queries":rows,
                "payloads_copied":self.payloads_copied,
                "promotion":"external-checker-only","digest":digest(rows)}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--root",default=str(Path(__file__).resolve().parents[1]))
    p.add_argument("--manifest",required=True);p.add_argument("--queries",required=True)
    p.add_argument("--overlay");p.add_argument("--out")
    a=p.parse_args();root=Path(a.root)
    queries=json.loads(Path(a.queries).read_text())
    overlay=json.loads(Path(a.overlay).read_text()) if a.overlay else []
    driver=CommonAtlasSearchDriver(root,a.manifest,overlay)
    result=driver.run_manifest(queries)
    raw=json.dumps(result,sort_keys=True,indent=2)+"\n"
    if a.out:Path(a.out).write_text(raw)
    print(raw,end="")


if __name__=="__main__":main()
