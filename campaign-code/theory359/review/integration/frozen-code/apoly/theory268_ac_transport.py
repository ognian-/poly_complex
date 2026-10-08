"""Paid row-permutation transports and witnessed S2-orbit path lifting."""
from __future__ import annotations

from dataclasses import asdict
import theory264_ac_receiver as ac


def swap_moves(source, i=0, j=1, spec=ac.ORDINARY):
    ac.validate_state(source, spec)
    if any(type(k) is not int or not 0 <= k < len(source) for k in (i,j)) or i == j:
        raise ac.GuardError('distinct addressed rows required')
    # Equality is literal equality; only then does swapping have zero native cost.
    if source[i] == source[j]:
        return ()
    if len(source[i]) > len(source[j]):
        i,j=j,i
    r=source[i]
    table=ac.move_table(spec)
    moves=[ac.Move('multiply',i,j,1),ac.Move('multiply',j,i,-1),
           ac.Move('multiply',i,j,1),ac.Move('invert',j)]
    moves += [ac.Move('conjugate',i,letter=-a) for a in r]
    return tuple(table.index(m) for m in moves)


def swapped(source, i=0, j=1):
    out=list(source);out[i],out[j]=out[j],out[i]
    return tuple(out)


def swap(source, i=0, j=1, spec=ac.ORDINARY, limits=ac.Limits()):
    moves=swap_moves(source,i,j,spec)
    cert=ac.replay(source,moves,spec=spec,target=swapped(source,i,j),limits=limits)
    m,n=sorted((len(source[i]),len(source[j])))
    total=sum(map(len,source))
    assert cert.atomic_length <= 4+m
    assert cert.peak_total_length <= total+max(n,2*m)
    assert cert.work <= (m+5)*total+n+m*m+4*m
    return cert


def permute(source, permutation):
    if type(permutation) is not tuple or any(type(k) is not int for k in permutation) or tuple(sorted(permutation)) != tuple(range(len(source))):
        raise ac.GuardError('literal row bijection required')
    out=[None]*len(source)
    for i,j in enumerate(permutation):out[j]=source[i]
    return tuple(out)


def relabel_move(move_id, permutation, spec=ac.ORDINARY):
    move=ac.decode(move_id,spec)
    if move.kind not in ('invert','multiply','conjugate'):
        raise ac.GuardError('rank-changing moves excluded from fixed-frame transport')
    if type(permutation) is not tuple or any(type(k) is not int for k in permutation) or tuple(sorted(permutation)) != tuple(range(len(permutation))):
        raise ac.GuardError('literal row bijection required')
    if move.i >= len(permutation) or (move.j is not None and move.j >= len(permutation)):
        raise ac.GuardError('move outside supplied permutation rank')
    transformed=ac.Move(move.kind,permutation[move.i],
        None if move.j is None else permutation[move.j],move.sign,move.letter)
    return ac.move_table(spec).index(transformed)


def representative(source):
    ac.validate_state(source,ac.ORDINARY)
    return min(source,swapped(source))


def fibre(source):
    rep=representative(source)
    return int(source != rep)


def lift(source, edges, target=None, limits=ac.Limits()):
    """Each edge has an actual canonical-source native witness, not orbit equality."""
    ac.validate_state(source,ac.ORDINARY)
    state=source;moves=[];fibres=[fibre(source)];edge_receipts=[]
    for edge in edges:
        u=tuple(tuple(w) for w in edge['source'])
        v=tuple(tuple(w) for w in edge['target'])
        if u != representative(state) or u != representative(u) or v != representative(v):
            raise ac.GuardError('wrong canonical representative boundary')
        move=edge['move'];w=ac.apply(u,move)
        if type(edge['target_fibre']) is not int or representative(w) != v or edge['target_fibre'] != fibre(w):
            raise ac.GuardError('unwitnessed quotient endpoint/fibre')
        transported=relabel_move(move,(1,0)) if fibre(state) else move
        before=state;state=ac.apply(state,transported)
        if representative(state) != v:
            raise ac.GuardError('transported native endpoint differs')
        moves.append(transported);fibres.append(fibre(state))
        edge_receipts.append({'representative_move':move,'transported_move':transported,
                              'literal_source':before,'literal_target':state})
    prefix=ac.replay(source,moves,limits=limits)
    alignment=()
    if target is not None:
        ac.validate_state(target,ac.ORDINARY)
        if representative(state) != representative(target):
            raise ac.GuardError('target outside final orbit')
        if state != target:alignment=swap_moves(state)
    certificate=ac.replay(source,tuple(moves)+alignment,target=target,limits=limits)
    return {'certificate':asdict(certificate),'prefix_certificate':asdict(prefix),
            'fibre_trace':fibres,'edges':edge_receipts,'paid_final_alignment':alignment,
            'quotient_steps':len(edges),'automatic_promotions':0}


def representative_edges(source, path):
    """Encode a native path as exact representative edge witnesses."""
    edges=[];state=source
    for move in path:
        rm=relabel_move(move,(1,0)) if fibre(state) else move
        u=representative(state);v=ac.apply(u,rm)
        edges.append({'source':u,'move':rm,'target':representative(v),'target_fibre':fibre(v)})
        state=ac.apply(state,move)
    return edges
