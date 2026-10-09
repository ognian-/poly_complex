"""Signed square attachments and dimension-independent, addressed Hom carriers.

The historical graph, its square completion, the deck quotient and the native
torus are different receivers.  No global higher-dimensional mesh is built.
Exact recipes are decoded from addresses; hashes are provenance, not admission.
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb, factorial, prod
import json

import theory334_overlap as integer
import theory339_overlap as aw
import theory343_overlap as native4
from theory316_services import literal as envelope

BASELINE = "0f1ce7377c7e119d811b1a3617b83ff320656bc0"
FOUNDATION = "14f680b01682bc7cae1e88d740a04c0c9626b7be"
SCHEMA = "Theory344SignedNativeAttachmentInput-v1"
OUTPUT_INTERFACE = "Theory344SignedNativeAttachment"
MODES = ("congruence-2cells", "arbitrary-dimensional-hierarchy")
DEFAULT_AXES = (3, 3, 3, 3, 3)
DEFAULT_STAGES = tuple(tuple(2 if a == i else 1 for a in range(5)) for i in reversed(range(5)))
ADDRESS_BUDGET = 100000
add, tensor_boundary, sign = aw.add, aw.tensor_boundary, integer.permutation_sign


def strict_int(value, low, high):
    return integer.integer(value, low, high)


def exact_literal(left,right):
    """Nested Boolean/numeric equality must not weaken literal recipe guards."""
    if type(left) is not type(right):return False
    if type(left) is dict:return set(left)==set(right) and all(exact_literal(left[k],right[k]) for k in right)
    if type(left) is list:return len(left)==len(right) and all(exact_literal(a,b) for a,b in zip(left,right))
    return left==right


def axes_guard(axes, minimum=3):
    if type(axes) not in (tuple, list) or not axes or any(type(a) is not int or a < minimum for a in axes):
        raise ValueError("positive ordinary dimension and literal integral periods required")
    return tuple(axes)


def faces(cell):
    return tuple((cell[:i]+cell[i+1:], (-1)**i) for i in range(len(cell))) if len(cell) > 1 else ()


def simplex_boundary(chain):
    return add(*[({face: coefficient*epsilon}, 1) for cell, coefficient in chain.items() for face, epsilon in faces(cell)])


def input_boundary(function, cell):
    return add(*[(function(face), epsilon) for face, epsilon in faces(cell)])


def hom_column(function, degree, cell):
    return add((tensor_boundary(function(cell)), 1), (input_boundary(function, cell), -(-1)**degree))


def closure(cell):
    return tuple(face for size in range(1, len(cell)+1) for face in combinations(cell, size))


# The source graph has historical lexicographic tuple vertices, not native IDs.
GRAPH_VERTICES = tuple(product(range(3), repeat=4))
GRAPH_VERTEX_INDEX = {vertex: i for i, vertex in enumerate(GRAPH_VERTICES)}
AXIS_PAIRS = tuple(combinations(range(4), 2))


def translate(vertex, displacement):
    return tuple((a+b) % 3 for a, b in zip(vertex, displacement))


def step(vertex, axis):
    return tuple((a+int(i == axis)) % 3 for i, a in enumerate(vertex))


def edge_address(vertex, axis):
    return 4*GRAPH_VERTEX_INDEX[tuple(vertex)]+axis


def decode_edge(address):
    strict_int(address, 0, 323)
    return GRAPH_VERTICES[address//4], address % 4


def square_address(vertex, directions):
    return 6*GRAPH_VERTEX_INDEX[tuple(vertex)]+AXIS_PAIRS.index(tuple(directions))


def decode_square(address):
    strict_int(address, 0, 485)
    return GRAPH_VERTICES[address//6], AXIS_PAIRS[address % 6]


def graph_boundary(chain):
    return add(*[({GRAPH_VERTEX_INDEX[vertex]: -coefficient,
                   GRAPH_VERTEX_INDEX[step(vertex, axis)]: coefficient}, 1)
                 for address, coefficient in chain.items() for vertex, axis in (decode_edge(address),)])


def square_boundary(address):
    vertex, (i, j) = decode_square(address)
    return {edge_address(vertex, i): 1, edge_address(step(vertex, i), j): 1,
            edge_address(step(vertex, j), i): -1, edge_address(vertex, j): -1}


def squares_boundary(chain):
    return add(*[(square_boundary(address), coefficient) for address, coefficient in chain.items()])


def tree_path(vertex):
    """The genuine rooted spanning tree: coordinates entered 3,2,1,0."""
    point, result = [0]*4, {}
    for axis in reversed(range(4)):
        for _ in range(vertex[axis]):
            result[edge_address(tuple(point), axis)] = 1
            point[axis] += 1
    return result


TREE_EDGES = frozenset(address for vertex in GRAPH_VERTICES for address in tree_path(vertex))
NON_TREE_EDGES = tuple(address for address in range(324) if address not in TREE_EDGES)


def graph_cycle(address):
    vertex, axis = decode_edge(address)
    return add((tree_path(vertex), 1), ({address: 1}, 1), (tree_path(step(vertex, axis)), -1))


def direction_loop(axis):
    strict_int(axis, 0, 3)
    point, result = [0]*4, {}
    for _ in range(3):
        result[edge_address(tuple(point), axis)] = 1
        point[axis] += 1
    return result


LOOP_CYCLE_EDGES = tuple(edge_address(tuple(2 if a == i else 0 for a in range(4)), i) for i in range(4))


def cycle_coordinates(chain):
    if graph_boundary(chain):
        raise ValueError("integer graph cycle required")
    coordinates = tuple(chain.get(address, 0) for address in NON_TREE_EDGES)
    recovered = add(*[(graph_cycle(address), value) for address, value in zip(NON_TREE_EDGES, coordinates)])
    if recovered != chain:
        raise ArithmeticError("spanning-tree cycle coordinates failed")
    return coordinates


def winding(chain):
    if graph_boundary(chain):
        raise ValueError("closed graph chain required for integral winding")
    result, totals = [0]*4, [0]*4
    for address, coefficient in chain.items():
        vertex, axis = decode_edge(address)
        totals[axis] += coefficient
        result[axis] += coefficient*int(vertex[axis] == 2)
    if totals != [3*a for a in result]:
        raise ArithmeticError("closed cycle has inconsistent unit-step and deck winding")
    return tuple(result)


def cubical_boundary(chain):
    """All actual product-circle cube addresses; this does not adjoin cubes."""
    result = []
    for (vertex, directions), coefficient in chain.items():
        for k, axis in enumerate(directions):
            face = directions[:k]+directions[k+1:]
            result.extend([({(step(vertex, axis), face): coefficient*(-1)**k}, 1),
                           ({(vertex, face): -coefficient*(-1)**k}, 1)])
    return add(*result)


def product_contraction(chain):
    """Integral tensor contraction of the four subdivided circle factors.

    K=sum (IP)^tensor a tensor h tensor Id; the Koszul sign records all
    preceding edge factors.  It constructs genuine cubes, never fake cells.
    """
    result = []
    for (vertex, directions), coefficient in chain.items():
        for axis in range(4):
            if axis in directions:
                continue
            earlier_edges = tuple(a for a in directions if a < axis)
            if any(vertex[a] != 2 for a in earlier_edges):
                continue
            for loop_positions in product(range(3), repeat=len(earlier_edges)):
                for t in range(vertex[axis]):
                    origin = list(vertex)
                    for a in range(axis):
                        origin[a] = 0
                    for a, position in zip(earlier_edges, loop_positions):
                        origin[a] = position
                    origin[axis] = t
                    cell = (tuple(origin), tuple(sorted(directions+(axis,))))
                    result.append(({cell: coefficient*(-1)**len(earlier_edges)}, 1))
    return add(*result)


def minimal_projection(chain):
    result = {}
    for (vertex, directions), coefficient in chain.items():
        if all(vertex[a] == 2 for a in directions):
            result[directions] = result.get(directions, 0)+coefficient
    return add((result, 1))


def minimal_inclusion(chain):
    return add(*[({(tuple(dict(zip(directions, point)).get(a, 0) for a in range(4)), directions): coefficient}, 1)
                 for directions, coefficient in chain.items() for point in product(range(3), repeat=len(directions))])


def cycle_filler(address):
    vertex, axis = decode_edge(address)
    cubes = product_contraction({(vertex, (axis,)): 1})
    result = {square_address(v, directions): coefficient for (v, directions), coefficient in cubes.items()}
    expected = add((graph_cycle(address), 1), (direction_loop(axis), -int(vertex[axis] == 2)))
    if squares_boundary(result) != expected:
        raise ArithmeticError("actual integral square filler does not kill the declared cycle")
    return result


def native_edge(address):
    vertex, axis = decode_edge(address)
    entered = tuple(native4.vertex_id(v, (3,)*4) for v in (vertex, step(vertex, axis)))
    return tuple(sorted(entered)), sign(entered)


def native_square(address):
    vertex, (i, j) = decode_square(address)
    vi, vj, vij = step(vertex, i), step(vertex, j), step(step(vertex, i), j)
    one = tuple(native4.vertex_id(v, (3,)*4) for v in (vertex, vi, vij))
    two = tuple(native4.vertex_id(v, (3,)*4) for v in (vertex, vj, vij))
    return {tuple(sorted(one)): sign(one), tuple(sorted(two)): -sign(two)}


def native_cube(vertex, directions):
    """Six actual native tetrahedra for a coordinate3-cube, not adjoined."""
    result = []
    for word in permutations(directions):
        point, entered = vertex, [native4.vertex_id(vertex, (3,)*4)]
        for axis in word:
            point = step(point, axis)
            entered.append(native4.vertex_id(point, (3,)*4))
        result.append(({tuple(sorted(entered)): sign(word)*sign(entered)}, 1))
    return add(*result)


def native_square_chain(chain):
    return add(*[(native_square(address), coefficient) for address, coefficient in chain.items()])


def plane_cycle(directions):
    return {square_address(tuple(dict(zip(directions, point)).get(a, 0) for a in range(4)), directions): 1
            for point in product(range(3), repeat=2)}


def square_recipe():
    return dict(schema="Theory344IndexedSquareCompletion-v1", coefficient="Z", periods=[3]*4,
                vertices="historical-lexicographic-tuples", edge_index="4*vertex+direction",
                square_index="6*vertex+lexicographic-axis-pair", orientation="increasing-axis-wedge",
                boundary="e(v,i)+e(v+ei,j)-e(v+ej,i)-e(v,j)",
                subdivision="[v,v+ei,v+ei+ej]-[v,v+ej,v+ei+ej] with sorted-basis signs",
                tree="root0;enter-coordinates3,2,1,0;no-seam-edge", cell_counts=[81,324,486],
                subdivided_cell_counts=[81,810,972], adjoined_three_cells=0,
                killed_cycle_addresses=[e for e in NON_TREE_EDGES if e not in LOOP_CYCLE_EDGES],
                surviving_cycle_addresses=list(LOOP_CYCLE_EDGES),
                filler="product-circle-contraction;decode cycle_filler(edge-address)",
                h2_generators="324 addressed cube boundaries (cubes not adjoined) and6 coordinate-plane9-square cycles",
                automatic_promotions=0)


def graph_attachment_certificate():
    model = native4.mesh((3,)*4)
    if len(TREE_EDGES) != 80 or len(NON_TREE_EDGES) != 244:
        raise ArithmeticError("historical graph spanning tree changed")
    for e in NON_TREE_EDGES:
        cycle_coordinates(graph_cycle(e))
        cycle_filler(e)
        expected = tuple(int(decode_edge(e)[1] == i and decode_edge(e)[0][i] == 2) for i in range(4))
        if winding(graph_cycle(e)) != expected:
            raise ArithmeticError("graph generator winding")
    seam_edges, triangles, bad_triangle_signs = 0, set(), 0
    for e in range(324):
        cell, epsilon = native_edge(e)
        if cell not in model["indices"][1]:
            raise ArithmeticError("graph edge outside actual native4-torus")
        seam_edges += int(epsilon < 0)
    for address in range(486):
        filler = native_square(address)
        triangles.update(filler)
        if any(t not in model["indices"][2] for t in filler):
            raise ArithmeticError("square filler outside native triangulation")
        embedded_boundary = add(*[({native_edge(e)[0]: c*native_edge(e)[1]}, 1)
                                  for e, c in square_boundary(address).items()])
        if simplex_boundary(filler) != embedded_boundary:
            raise ArithmeticError("native square boundary lost a seam/permutation sign")
        bad_triangle_signs += int(simplex_boundary({t: 1 for t in filler}) != embedded_boundary)
    if len(triangles) != 972:
        raise ArithmeticError("native square triangulation is not injective on triangles")
    equivariant = 0
    for displacement in GRAPH_VERTICES:
        image = lambda vertex: native4.vertex_id(translate(native4.vertex_point(vertex, (3,)*4), displacement), (3,)*4)
        for address in range(486):
            vertex, pair = decode_square(address)
            transported = add(*[({tuple(sorted(image(v) for v in triangle)): coefficient*sign(tuple(image(v) for v in triangle))}, 1)
                                for triangle, coefficient in native_square(address).items()])
            if transported != native_square(square_address(translate(vertex, displacement), pair)):
                raise ArithmeticError("signed deck action failed on native square filler")
            equivariant += 1
    contraction_columns = 0
    for degree in range(3):
        for vertex in GRAPH_VERTICES:
            for directions in combinations(range(4), degree):
                cell = {(vertex, directions): 1}
                lhs = add((cubical_boundary(product_contraction(cell)), 1),
                          (product_contraction(cubical_boundary(cell)), 1))
                rhs = add((cell, 1), (minimal_inclusion(minimal_projection(cell)), -1))
                if lhs != rhs:
                    raise ArithmeticError("integral product contraction identity")
                contraction_columns += 1
    for vertex in GRAPH_VERTICES:
        for directions in combinations(range(4), 3):
            native = native_cube(vertex, directions)
            if any(t not in model["indices"][3] for t in native):
                raise ArithmeticError("ambient cube filler lacks actual tetrahedra")
            cube_boundary = cubical_boundary({(vertex, directions): 1})
            target = {square_address(v, pair): value for (v, pair), value in cube_boundary.items()}
            if simplex_boundary(native) != native_square_chain(target):
                raise ArithmeticError("actual cube filler does not fill its retained H2 cycle")
    for pair in AXIS_PAIRS:
        if squares_boundary(plane_cycle(pair)):
            raise ArithmeticError("coordinate-plane generator is not closed")
    return dict(recipe=square_recipe(), graph_H1=dict(rank=244, torsion=[], cycle_basis_count=244),
                attached_H1=dict(rank=4, torsion=[], square_boundary_rank=240,
                                 killed_primitive_generators=240, winding_generators="four3-edge coordinate loops"),
                attached_H2=dict(rank=246, torsion=[], adjoined_three_cells=0,
                                 ambient_native_cube_boundary_subgroup_rank=240,
                                 residual_plane_classes=6, generator_recipe="324 cube boundaries+6 plane cycles"),
                subdivision=dict(vertices=81, edges=810, triangles=972, boundary2_rank=726,
                                 diagonal_edge_triangle_elimination="486 coefficient-one cancelling pairs"),
                equivariance=dict(deck_group="(Z/3)^4", deck_translations=81,
                                  signed_square_squares_checked=equivariant),
                exact_checks=dict(graph_cycle_columns=244, product_contraction_columns=contraction_columns,
                                  native_square_fillers=486, native_cube_fillers=324,
                                  erased_graph_orientation_bad_edges=seam_edges,
                                  erased_triangle_sign_bad_squares=bad_triangle_signs),
                fold=dict(bare_bouquet=dict(vertices=1, loops=4, topological_square_extension=False,
                                           obstruction="reduced free-group commutator i,j,-i,-j is nonempty",
                                           degree2_zero_extension_is_only_chain_map=True),
                          honest_deck_quotient=dict(vertices=1, loops=4, commutator_two_cells=6,
                                                   H1_rank=4,H2_rank=6),
                          integral_H1_matrix=[[3*int(i==j) for j in range(4)] for i in range(4)],
                          graph_H1_kernel_rank=240, completed_H1_kernel_rank=0,
                          image_lattice="3Z^4", integral_cokernel_invariants=[3]*4,
                          Q_rank=4, F3_rank=0, vertex_occurrences_erased=80,
                          integral_H2_image_lattice="9Z^6", integral_H2_cokernel_invariants=[9]*6),
                graph_torus_identification=False, building_identification=False,
                homology_equivalence_claimed=False, automatic_promotions=0)


@lru_cache(None)
def block_words(dimension, degree):
    """Lossless canonical cell order, independent of global mesh generation."""
    strict_int(dimension, 1, 6)
    strict_int(degree, 0, dimension)
    if degree == 0:
        return ((),)
    return tuple(tuple(tuple(a for a, label in enumerate(labels) if label == k) for k in range(1, degree+1))
                 for labels in product(range(degree+1), repeat=dimension)
                 if all(k in labels for k in range(1, degree+1)))


def cell_counts(axes):
    dimension, volume = len(axes), prod(axes)
    return tuple(volume*sum((-1)**j*comb(k,j)*(k+1-j)**dimension for j in range(k+1)) for k in range(dimension+1))


def normalized_lift(axes, cell):
    axes = axes_guard(axes)
    if type(cell) is not tuple or cell != tuple(sorted(set(cell))) or not 1 <= len(cell) <= len(axes)+1:
        raise ValueError("actual distinct sorted native simplex required")
    if any(type(v) is not int or not 0 <= v < prod(axes) for v in cell):
        raise ValueError("native vertex outside declared periods")
    anchor = native4.vertex_point(cell[0], axes)
    result = []
    for vertex in cell:
        point = native4.vertex_point(vertex, axes)
        delta = tuple((b-a) % period for a,b,period in zip(anchor,point,axes))
        if any(v not in (0,1,p-1) for v,p in zip(delta,axes)):
            raise ValueError("non-unit native lift")
        result.append(tuple(a+(-1 if v==p-1 else v) for a,v,p in zip(anchor,delta,axes)))
    geometric = tuple(sorted(result, key=lambda p: (sum(p),p)))
    if any(any(b<a or b-a>1 for a,b in zip(geometric[0],point)) for point in geometric):
        raise ValueError("vertices are not in a single actual unit cube")
    if any(any(b<a for a,b in zip(one,two)) for one,two in zip(geometric,geometric[1:])):
        raise ValueError("native simplex is not a Boolean coordinate chain")
    return tuple(result)


def cell_address(axes, cell):
    lifted = normalized_lift(axes, cell)
    geometric = tuple(sorted(lifted, key=lambda p:(sum(p),p)))
    word = tuple(tuple(a for a,(u,v) in enumerate(zip(one,two)) if v>u) for one,two in zip(geometric,geometric[1:]))
    degree = len(cell)-1
    index = native4.vertex_id(geometric[0],axes)*len(block_words(len(axes),degree))+block_words(len(axes),degree).index(word)
    return degree,index


def cell_record(axes, degree, index):
    axes = axes_guard(axes)
    strict_int(degree,0,len(axes))
    words = block_words(len(axes),degree)
    strict_int(index,0,prod(axes)*len(words)-1)
    origin_index, word_index = divmod(index,len(words))
    origin, word = native4.vertex_point(origin_index,axes), words[word_index]
    point, entered = list(origin), [origin_index]
    for block in word:
        for axis in block:
            point[axis] += 1
        entered.append(native4.vertex_id(point,axes))
    cell = tuple(sorted(entered))
    normalized_lift(axes,cell)
    if cell_address(axes,cell) != (degree,index):
        raise ArithmeticError("indexed native cell decoder not lossless")
    return dict(degree=degree,index=index,vertices=list(cell),
                ordered_lifted_grid=[list(p) for p in normalized_lift(axes,cell)],
                boundary=[[cell_address(axes,face)[1],epsilon] for face,epsilon in faces(cell)],
                orientation_coefficient=sign(tuple(a for block in word for a in block))*sign(entered) if degree==len(axes) else 0)


class Images:
    def __init__(self,source,target):
        self.source,self.target=source,target
    def __getitem__(self,vertex):
        return native4.vertex_id(native4.vertex_point(vertex,self.source),self.target)


class IndexedHierarchy:
    """Canonical ALL-COLUMN recipes; only explicitly forced addresses run."""
    def __init__(self,axes=DEFAULT_AXES,stages=DEFAULT_STAGES,address_budget=ADDRESS_BUDGET):
        self.axes=axes_guard(axes)
        strict_int(len(axes),1,6)
        if type(stages) not in (tuple,list) or not stages or len(stages)>8:
            raise ValueError("one to eight ordered stage occurrences required in indexed pilot")
        self.stages=tuple(axes_guard(stage,1) for stage in stages)
        if any(len(s)!=len(axes) for s in self.stages):
            raise ValueError("stage dimension mismatch")
        self.budget=strict_int(address_budget,1,ADDRESS_BUDGET)
        self.dimensions=[self.axes]
        for stage in self.stages:
            self.dimensions.append(tuple(a*b for a,b in zip(self.dimensions[-1],stage)))
        self.dimensions=tuple(self.dimensions)
        self.checked_addresses=set()
        self.H=lru_cache(None)(self._H)
        self.lifts=lru_cache(None)(self._lifts)

    def points_guard(self,points):
        if type(points) is not tuple or len(points)<2 or any(type(p) is not int for p in points) or tuple(sorted(set(points)))!=points or not 0<=points[0]<points[-1]<=len(self.stages):
            raise ValueError("strictly addressed ordered stage endpoints required")

    def images(self,i,j):
        return Images(self.dimensions[j],self.dimensions[i])

    def _lifts(self,i,j,cell):
        target,source=self.dimensions[i],self.dimensions[j]
        points=normalized_lift(target,cell)
        result=[]
        sheets=tuple(b//a for a,b in zip(target,source))
        if prod(sheets)>256:
            raise ValueError("indexed pilot full-sheet budget256 exceeded")
        for address in product(*(range(s) for s in sheets)):
            entered=tuple(native4.vertex_id(tuple(p[a]+address[a]*target[a] for a in range(len(target))),source) for p in points)
            sigma=tuple(sorted(entered));epsilon=sign(entered)
            normalized_lift(source,sigma)
            projected=tuple(self.images(i,j)[v] for v in sigma)
            if tuple(sorted(projected))!=cell or sign(projected)!=epsilon:
                raise ArithmeticError("actual signed indexed full lift failed")
            result.append((sigma,epsilon,address))
        if len({row[0] for row in result})!=prod(sheets):
            raise ArithmeticError("indexed full-sheet collision")
        return tuple(result)

    def mark(self,points,cell):
        address=(points,cell_address(self.dimensions[points[0]],cell))
        self.checked_addresses.add(address)
        if len(self.checked_addresses)>self.budget:
            raise ValueError("explicit recursive kernel-address budget exhausted")

    def A(self,function,i,k,cell):
        return add(*[(aw.map_first(function(sigma),self.images(i,k)),epsilon) for sigma,epsilon,_ in self.lifts(i,k,cell)])

    def B(self,chain,k,j):
        return add(*[({(left,sigma):value*epsilon},1) for (left,right),value in chain.items() for sigma,epsilon,_ in self.lifts(k,j,right)])

    def D(self,i,j,cell):
        return add((add(*[(aw.map_first(aw.diagonal(sigma),self.images(i,j)),epsilon) for sigma,epsilon,_ in self.lifts(i,j,cell)]),1),
                   (self.B(aw.diagonal(cell),i,j),-1))

    def delta(self,points,cell):
        """Standard signed bar differential, including BOTH outer actions."""
        self.points_guard(points)
        n=len(points)-2
        if n<1:
            raise ValueError("bar residual requires at least two blocks")
        terms=[(self.A(lambda sigma:self.H(points[1:],sigma),points[0],points[1],cell),1)]
        terms.extend((self.H(points[:k]+points[k+1:],cell),(-1)**k) for k in range(1,n+1))
        terms.append((self.B(self.H(points[:-1],cell),points[-2],points[-1]),(-1)**(n+1)))
        return add(*terms)

    def residual(self,points,cell):
        n=len(points)-1
        return self.D(points[0],points[-1],cell) if n==1 else add((self.delta(points,cell),-1 if n==2 else 1))

    def carrier_check(self,chain,points,cell):
        n,i,j=len(points)-1,points[0],points[-1]
        sheets=[set(sigma) for sigma,_,_ in self.lifts(i,j,cell)]
        for (left,right),value in chain.items():
            if type(value) is not int or not value or len(left)-1<n or len(left)+len(right)-2!=len(cell)-1+n or not set(left)<=set(cell) or sum(set(right)<=sigma for sigma in sheets)!=1:
                raise ArithmeticError("wrong-degree, cross-sheet or non-native hierarchy carrier")
            normalized_lift(self.dimensions[i],left)
            normalized_lift(self.dimensions[j],right)

    def _H(self,points,cell):
        self.points_guard(points)
        normalized_lift(self.dimensions[points[0]],cell)
        self.mark(points,cell)
        n,i,j=len(points)-1,points[0],points[-1]
        if n==1:
            result=add(*[(aw.map_first(aw.order_homotopy(sigma,self.images(i,j)),self.images(i,j)),epsilon)
                         for sigma,epsilon,_ in self.lifts(i,j,cell)])
        elif n>len(cell)-1:
            result={}
        else:
            inner=add((self.residual(points,cell),1),(input_boundary(lambda face:self.H(points,face),cell),(-1)**n))
            if tensor_boundary(inner):
                raise ArithmeticError("higher Hom recursion lost an input differential or bar sign")
            terms=[]
            for sigma,_,_ in self.lifts(i,j,cell):
                sheet={pair:value for pair,value in inner.items() if set(pair[1])<=set(sigma)}
                if tensor_boundary(sheet):
                    raise ArithmeticError("carrier sheet has nonzero residual boundary")
                anchor=next(v for v in sigma if self.images(i,j)[v]==cell[0])
                terms.append((aw.tensor_cone(sheet,cell[0],anchor),1))
            result=add(*terms)
            if tensor_boundary(result)!=inner:
                raise ArithmeticError("native integral carrier contraction failed")
        self.carrier_check(result,points,cell)
        return result

    def minimum_component(self,points,cell):
        self.points_guard(points)
        n,i,j=len(points)-1,points[0],points[-1]
        result,receipts={},[]
        for sigma,epsilon,address in self.lifts(i,j,cell):
            native=[min(self.images(stage,j)[v] for v in sigma) for stage in points]
            common=[self.images(i,stage)[vertex] for stage,vertex in zip(points,native)]
            if len(set(common))!=len(common):
                continue
            bracket=tuple(sorted(common));coefficient=(1 if n==1 else -1)*epsilon*sign(common)
            result[bracket,sigma]=coefficient
            receipts.append(dict(full_source_cell=list(sigma),sheet_address=list(address),
                                 stage_native_minima=native,common_base_minima=common,
                                 lift_sign=epsilon,bracket_coefficient=coefficient))
        return result,receipts

    def recipe(self):
        return dict(schema="Theory344IndexedOrdinaryDimensionalTower-v1",dimension=len(self.axes),
                    stages=[list(s) for s in self.stages],occurrence_count=len(self.dimensions),
                    occurrences=[dict(occurrence=i,axes=list(a),cell_counts=list(cell_counts(a))) for i,a in enumerate(self.dimensions)],
                    cell_index="origin-native-id*block-word-count+surjective-axis-label-word-index",
                    block_order="lexicographic-axis-labels0..degree;each1..degree-occurs",
                    lift="least-native-id-anchor;unique-minus1-zero-plus1;Boolean-chain-check",
                    boundary="signed-vertex-deletion",orientation="dx0-wedge-...-dx(D-1)",
                    differential="Hom-degree-n: dH-(-1)^n H(input-boundary)",
                    recurrence="H1=lifted-AW-order-homotopy;H2=filler(-deltaH1);Hn=filler(deltaH(n-1)) for n>=3",
                    filler="sheet-local h(C+(-1)^n Hn(input-boundary))",
                    global_mesh_materialized=0,automatic_promotions=0)


def witness_cell(chart):
    dimension=len(chart.axes)
    if len(chart.stages)!=dimension:
        raise ValueError("axis-doubling witness needs dimension stage occurrences")
    axes=[next(a for a,s in enumerate(stage) if s==2) for stage in chart.stages]
    if set(axes)!=set(range(dimension)) or any(stage!=tuple(2 if a==axis else 1 for a in range(dimension)) for stage,axis in zip(chart.stages,axes)):
        raise ValueError("one distinct axis doubling per stage required for this witness recipe")
    point=[a-1 for a in chart.axes];entered=[native4.vertex_id(point,chart.axes)]
    for axis in reversed(axes):
        point[axis]+=1;entered.append(native4.vertex_id(point,chart.axes))
    return tuple(sorted(entered))


def encode_tensor(chain):
    return [[list(left),list(right),value] for (left,right),value in sorted(chain.items())]


def coefficient_recipe(axes,degree,kind="sparse",entries=None):
    axes=axes_guard(axes);strict_int(degree,0,len(axes))
    result=dict(schema="Theory344IndexedIntegralCochain-v1",axes=list(axes),degree=degree,
                coefficient_count=cell_counts(axes)[degree],cell_order="origin-and-surjective-axis-label-word",kind=kind)
    if kind=="sparse":result.update(default=0,entries=entries or [])
    elif kind=="chunks":result.update(chunks=entries or [])
    elif kind=="affine":result.update(multiplier=7,offset=3,modulus=13,center=6)
    else:raise ValueError("static lossless coefficient recipe required")
    return result


class IndexedCochain:
    """Validate EVERY entered coefficient; read addressed values without a mesh.

    Chunks encode an arbitrary full vector only when it fits the unchanged
    ingress envelope.  A sparse or affine recipe is an exact different input,
    not permission to approximate a rejected oversized arbitrary vector.
    """
    def __init__(self,recipe,axes,degree):
        envelope(recipe)
        self.axes=axes_guard(axes);self.degree=strict_int(degree,0,len(axes))
        kind=recipe.get("kind") if type(recipe) is dict else None
        expected=coefficient_recipe(axes,degree,kind)
        fixed={"schema","axes","degree","coefficient_count","cell_order","kind"}
        if set(recipe)!=set(expected) or any(type(recipe[k]) is not type(expected[k]) or recipe[k]!=expected[k] for k in fixed):
            raise ValueError("altered indexed cochain coefficient/domain/grading/count/order")
        self.kind=kind;self.count=expected['coefficient_count'];self.data={};self.chunks=[]
        if kind=="sparse":
            if type(recipe['default']) is not int or recipe['default']!=0 or type(recipe['entries']) is not list:
                raise ValueError("canonical sparse zero default required")
            previous=-1
            for row in recipe['entries']:
                if type(row) is not list or len(row)!=2:
                    raise ValueError("addressed integer coefficient pair required")
                index=strict_int(row[0],0,self.count-1);value=strict_int(row[1],-64,64)
                if index<=previous:raise ValueError("duplicate or reordered cochain index")
                self.data[index]=value;previous=index
        elif kind=="chunks":
            if type(recipe['chunks']) is not list:raise ValueError("literal full cochain chunk list required")
            offset=0
            for row in recipe['chunks']:
                if type(row) is not list or len(row)!=2 or type(row[0]) is not int or row[0]!=offset or type(row[1]) is not list or not 1<=len(row[1])<=4000:
                    raise ValueError("contiguous bounded full cochain chunks required")
                values=tuple(strict_int(v,-64,64) for v in row[1]);self.chunks.append((offset,values));offset+=len(values)
            if offset!=self.count:raise ValueError("missing or surplus full cochain coefficients")
        else:
            if any(type(recipe[k]) is not int or recipe[k]!=expected[k] for k in set(expected)-fixed):
                raise ValueError("changed static affine coefficient recipe")

    def at_index(self,index):
        strict_int(index,0,self.count-1)
        if self.kind=="sparse":return self.data.get(index,0)
        if self.kind=="affine":return (7*index+3)%13-6
        for start,values in self.chunks:
            if start<=index<start+len(values):return values[index-start]
        raise ArithmeticError("validated cochain lost an index")

    def __call__(self,cell):
        if len(cell)-1!=self.degree:return 0
        return self.at_index(cell_address(self.axes,cell)[1])

    def coboundary(self,cell):
        return sum(epsilon*self(face) for face,epsilon in faces(cell)) if len(cell)-1==self.degree+1 else 0


def cochain_identity(function,degree,cell,a,b):
    """FULL nonclosed identity on one addressed input, including both jets."""
    evaluate=lambda chain,x,y:sum(value*x(left)*y(right) for (left,right),value in chain.items())
    boundary_value=evaluate(hom_column(function,degree,cell),a,b)
    da=evaluate(function(cell),a.coboundary,b)
    db=evaluate(function(cell),a,b.coboundary)
    dK=sum(epsilon*evaluate(function(face),a,b) for face,epsilon in faces(cell))
    rhs=da+(-1)**a.degree*db-(-1)**degree*dK
    if boundary_value!=rhs:raise ArithmeticError("nonclosed cochain identity lost a differential jet/sign")
    return dict(boundary_value=boundary_value,K_da_b=da,K_a_db=db,dK=dK,
                tensor_Koszul_sign=(-1)**a.degree,Hom_input_sign=-(-1)**degree,
                full_nonclosed_identity=True)


def hierarchy_certificate(axes=DEFAULT_AXES,stages=DEFAULT_STAGES,address_budget=ADDRESS_BUDGET):
    chart=IndexedHierarchy(axes,stages,address_budget)
    cell=witness_cell(chart);checked=closure(cell);points=tuple(range(len(stages)+1))
    comparisons=0;input_face_nonzero=0;summary={}
    for n in range(1,len(stages)+1):
        endpoints=tuple(range(n+1));columns={face:chart.H(endpoints,face) for face in checked}
        for face in checked:
            lhs=hom_column(lambda tau:chart.H(endpoints,tau),n,face)
            if lhs!=chart.residual(endpoints,face):
                raise ArithmeticError("complete signed higher Hom equation failed on addressed closure")
            full_right={pair:value for pair,value in columns[face].items() if len(pair[1])==len(face)}
            if full_right!=chart.minimum_component(endpoints,face)[0]:
                raise ArithmeticError("transported-minimum coefficient disagrees with full recursion")
            comparisons+=1
        input_face_nonzero+=int(bool(input_boundary(lambda face:chart.H(endpoints,face),cell)))
        summary[str(n)]=dict(nonzero_columns=sum(bool(v) for v in columns.values()),signed_entries=sum(len(v) for v in columns.values()),
                             top_bidegrees=sorted({(len(a)-1,len(b)-1) for a,b in columns[cell]}))
    H=chart.H(points,cell);C=chart.residual(points,cell)
    if not H or H!=chart.minimum_component(points,cell)[0]:
        raise ArithmeticError("next native witness is vacuous or fabricated")
    addressed=[[list(p),degree,index] for p,(degree,index) in sorted(chart.checked_addresses)]
    sigma=next(iter(H))[1];dimension=len(axes)
    a=IndexedCochain(coefficient_recipe(chart.axes,dimension-1,entries=[[cell_address(chart.axes,cell[1:])[1],1]]),chart.axes,dimension-1)
    b=IndexedCochain(coefficient_recipe(chart.dimensions[-1],dimension,entries=[[cell_address(chart.dimensions[-1],sigma)[1],1]]),chart.dimensions[-1],dimension)
    first=cochain_identity(lambda face:chart.H(points,face),dimension,cell,a,b)
    a2=IndexedCochain(coefficient_recipe(chart.axes,dimension,entries=[[cell_address(chart.axes,cell)[1],1]]),chart.axes,dimension)
    b2=IndexedCochain(coefficient_recipe(chart.dimensions[-1],dimension-1,entries=[[cell_address(chart.dimensions[-1],sigma[1:])[1],1]]),chart.dimensions[-1],dimension-1)
    second=cochain_identity(lambda face:chart.H(points,face),dimension,cell,a2,b2)
    return dict(recipe=chart.recipe(),input_cell_record=cell_record(chart.axes,*cell_address(chart.axes,cell)),
                checked_input_addresses=[list(cell_address(chart.axes,f)) for f in checked],
                checked_input_columns=len(checked),complete_Hom_equations_checked=comparisons,
                recursively_materialized_kernel_addresses=addressed,address_budget=address_budget,
                hierarchy_summary=summary,next_Hom_degree=len(stages),
                next_attachment=encode_tensor(H),next_residual=encode_tensor(C),
                witness_minima=chart.minimum_component(points,cell)[1],
                nonclosed_cochain_profiles=[dict(p=dimension-1,q=dimension,identity=first),dict(p=dimension,q=dimension-1,identity=second)],
                nonzero_input_face_hierarchies=input_face_nonzero,
                global_mesh_materialized=False,global_Hom_exhausted=False,
                arbitrary_A_infinity_claim=False,automatic_promotions=0)


def fixture(mode="congruence-2cells"):
    if mode not in MODES:
        raise ValueError("named native344 mode required")
    chart=IndexedHierarchy()
    recipe=square_recipe() if mode==MODES[0] else chart.recipe()
    return dict(schema=SCHEMA,input_sort=SCHEMA,mode=mode,baseline=BASELINE,foundation=FOUNDATION,
                coefficient="Z",authority="guarded native construction and receiver-local checks;root adjudicates",
                recipe=recipe,address_budget=ADDRESS_BUDGET,automatic_promotions=0)


def receive_packet(packet):
    envelope(packet)
    if type(packet) is not dict:
        raise ValueError("literal signed native attachment input required")
    expected=fixture(packet.get("mode"))
    if not exact_literal(packet,expected):
        raise ValueError("changed native receiver/coefficient/occurrence/orientation/authority/budget recipe")
    result=graph_attachment_certificate() if packet["mode"]==MODES[0] else hierarchy_certificate()
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=dict(output_sort=OUTPUT_INTERFACE,mode=packet["mode"],
                construction=result,standing_hard_gate_discharged=False,automatic_promotions=0)),automatic_promotions=0)


analyze=execute=receive_packet


def certificate():
    return dict(schema="Theory344NativeGeometryEvidence-v1",baseline=BASELINE,foundation=FOUNDATION,
                modes={mode:receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},automatic_promotions=0)


if __name__=="__main__":
    parser=ArgumentParser();parser.add_argument("--mode",choices=MODES);args=parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(),sort_keys=True,separators=(",",":")))
