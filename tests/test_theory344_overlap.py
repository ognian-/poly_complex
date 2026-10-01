"""Independent integral graph matrices and recursive higher-carrier oracle.

The Hom oracle never calls production H, delta, residual, cone or minima.
It reconstructs the supposedly zero low inputs instead of shortcutting them.
"""
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod
import json
import unittest

import theory344_overlap as n
import theory343_overlap as old
from theory316_services import literal as envelope


def parity(sequence):
    return (-1)**sum(a>b for k,a in enumerate(sequence) for b in sequence[k+1:])


def add(*terms):
    result={}
    for chain,multiplier in terms:
        for term,value in chain.items():
            result[term]=result.get(term,0)+multiplier*value
    return {term:value for term,value in result.items() if value}


def faces(cell):
    return [(cell[:k]+cell[k+1:],(-1)**k) for k in range(len(cell))] if len(cell)>1 else []


def boundary(chain):
    return add(*[({(face,right):value*epsilon},1) for (left,right),value in chain.items() for face,epsilon in faces(left)],
               *[({(left,face):value*(-1)**(len(left)-1)*epsilon},1) for (left,right),value in chain.items() for face,epsilon in faces(right)])


def input_faces(function,cell):
    return add(*[(function(face),epsilon) for face,epsilon in faces(cell)])


def cone(chain,left_anchor,right_anchor):
    result=[]
    for (left,right),value in chain.items():
        if left_anchor not in left:
            entered=(left_anchor,)+left
            result.append(({(tuple(sorted(entered)),right):value*parity(entered)},1))
        if len(left)==1 and right_anchor not in right:
            entered=(right_anchor,)+right
            result.append(({((left_anchor,),tuple(sorted(entered))):value*parity(entered)},1))
    return add(*result)


def vertex(point,axes):
    return sum((point[a]%axes[a])*prod(axes[:a]) for a in range(len(axes)))


def point(value,axes):
    return tuple((value//prod(axes[:a]))%axes[a] for a in range(len(axes)))


class Oracle:
    def __init__(self,axes=n.DEFAULT_AXES,stages=n.DEFAULT_STAGES):
        self.axes=[tuple(axes)]
        for stage in stages:
            self.axes.append(tuple(a*b for a,b in zip(self.axes[-1],stage)))
        self.H=lru_cache(None)(self._H)
        self.lifts=lru_cache(None)(self._lifts)

    def image(self,value,i,j):
        return vertex(point(value,self.axes[j]),self.axes[i])

    def _lifts(self,i,j,cell):
        target,source=self.axes[i],self.axes[j]
        anchor=point(cell[0],target)
        lifts=[]
        for value in cell:
            p=point(value,target)
            coordinates=[]
            for a,b,period in zip(anchor,p,target):
                options=[b+shift*period for shift in (-1,0,1) if abs(b+shift*period-a)<=1]
                assert len(options)==1
                coordinates.append(options[0])
            lifts.append(tuple(coordinates))
        result=[]
        for address in product(*(range(b//a) for a,b in zip(target,source))):
            entered=tuple(vertex(tuple(p[a]+address[a]*target[a] for a in range(len(target))),source) for p in lifts)
            result.append((tuple(sorted(entered)),parity(entered)))
        return tuple(result)

    def project(self,chain,i,j):
        return add(*[({(tuple(sorted(self.image(v,i,j) for v in left)),right):value*parity(tuple(self.image(v,i,j) for v in left))},1)
                     for (left,right),value in chain.items()])

    def A(self,function,i,k,cell):
        return add(*[(self.project(function(sigma),i,k),epsilon) for sigma,epsilon in self.lifts(i,k,cell)])

    def B(self,chain,k,j):
        return add(*[({(left,sigma):value*epsilon},1) for (left,right),value in chain.items() for sigma,epsilon in self.lifts(k,j,right)])

    def diagonal(self,cell,order):
        return {(tuple(sorted(order[:k+1])),tuple(sorted(order[k:]))):parity(order)*parity(order[:k+1])*parity(order[k:])
                for k in range(len(order))}

    def _H(self,points,cell):
        degree=len(points)-1;i,j=points[0],points[-1]
        if degree==1:
            @lru_cache(None)
            def order_homotopy(sigma):
                if len(sigma)==1:return {}
                order=tuple(sorted(sigma,key=lambda value:self.image(value,i,j)))
                inner=add((self.diagonal(sigma,sigma),1),(self.diagonal(sigma,order),-1),
                          (input_faces(order_homotopy,sigma),-1))
                assert not boundary(inner)
                answer=cone(inner,order[0],order[0]);assert boundary(answer)==inner
                return answer
            return add(*[(self.project(order_homotopy(sigma),i,j),epsilon) for sigma,epsilon in self.lifts(i,j,cell)])
        inner=add((self.residual(points,cell),1),(input_faces(lambda face:self.H(points,face),cell),(-1)**degree))
        assert not boundary(inner)
        result=[]
        for sigma,_ in self.lifts(i,j,cell):
            sheet={pair:value for pair,value in inner.items() if set(pair[1])<=set(sigma)}
            anchor=next(v for v in sigma if self.image(v,i,j)==cell[0])
            result.append((cone(sheet,cell[0],anchor),1))
        answer=add(*result);assert boundary(answer)==inner
        return answer

    def residual(self,points,cell):
        degree=len(points)-1;i,j=points[0],points[-1]
        if degree==1:
            return add((add(*[(self.project(self.diagonal(sigma,sigma),i,j),epsilon) for sigma,epsilon in self.lifts(i,j,cell)]),1),
                       (self.B(self.diagonal(cell,cell),i,j),-1))
        terms=[(self.A(lambda sigma:self.H(points[1:],sigma),i,points[1],cell),1)]
        for k in range(1,degree):
            terms.append((self.H(points[:k]+points[k+1:],cell),(-1)**k))
        terms.append((self.B(self.H(points[:-1],cell),points[-2],j),(-1)**degree))
        return add((add(*terms),-1 if degree==2 else 1))


class IntegralSquareAttachments(unittest.TestCase):
    def test_independent_Smith_boundary_cycles_and_modular_fold(self):
        from sage.all import ZZ,GF,matrix
        vertices=list(product(range(3),repeat=4));lookup={v:i for i,v in enumerate(vertices)}
        edges=[(v,a) for v in vertices for a in range(4)];edge_lookup={e:i for i,e in enumerate(edges)}
        delta=lambda v,a:tuple((x+int(i==a))%3 for i,x in enumerate(v))
        d1=matrix(ZZ,81,324)
        for column,(v,a) in enumerate(edges):
            d1[lookup[v],column]=-1;d1[lookup[delta(v,a)],column]=1
        d2=matrix(ZZ,324,486)
        for column,(v,(i,j)) in enumerate((v,pair) for v in vertices for pair in combinations(range(4),2)):
            for e,c in [((v,i),1),((delta(v,i),j),1),((delta(v,j),i),-1),((v,j),-1)]:
                d2[edge_lookup[e],column]+=c
        self.assertTrue((d1*d2).is_zero())
        self.assertEqual(d1.rank(),80)
        cycles=matrix(ZZ,324,244)
        for j,e in enumerate(n.NON_TREE_EDGES):
            for address,value in n.graph_cycle(e).items():cycles[address,j]=value
        self.assertTrue((d1*cycles).is_zero())
        coordinate_d2=d2.matrix_from_rows(list(n.NON_TREE_EDGES))
        self.assertEqual(cycles*coordinate_d2,d2)
        invariants=list(coordinate_d2.elementary_divisors())
        self.assertEqual(invariants,[1]*240+[0]*4)
        self.assertEqual(coordinate_d2.change_ring(GF(3)).rank(),240)
        fold=matrix(ZZ,4,324)
        for j,(_,axis) in enumerate(edges):fold[axis,j]=1
        self.assertTrue((fold*d2).is_zero())
        fold_cycles=fold*cycles
        self.assertEqual(list(fold_cycles.elementary_divisors()),[3]*4)
        self.assertEqual(fold_cycles.change_ring(GF(3)).rank(),0)
        self.assertEqual(486-coordinate_d2.rank(),246)

    def test_all240_primitive_killed_cycles_have_native_signed_fillers(self):
        self.assertEqual(len(n.TREE_EDGES),80)
        for e in n.NON_TREE_EDGES:
            v,axis=n.decode_edge(e);cycle=n.graph_cycle(e)
            self.assertFalse(n.graph_boundary(cycle))
            self.assertEqual(n.winding(cycle),tuple(int(a==axis and v[a]==2) for a in range(4)))
            filler=n.cycle_filler(e)
            rhs=add((cycle,1),(n.direction_loop(axis),-int(v[axis]==2)))
            self.assertEqual(n.squares_boundary(filler),rhs)
            native_rhs=add(*[({n.native_edge(address)[0]:c*n.native_edge(address)[1]},1) for address,c in rhs.items()])
            self.assertEqual(n.simplex_boundary(n.native_square_chain(filler)),native_rhs)
            self.assertEqual(bool(rhs),e not in n.LOOP_CYCLE_EDGES)

    def test_H2_cubes_not_adjoined_and_generators_span_integrally(self):
        from sage.all import ZZ,matrix
        columns=[]
        for v in n.GRAPH_VERTICES:
            for directions in combinations(range(4),3):
                chain=n.cubical_boundary({(v,directions):1})
                row={n.square_address(vertex,pair):value for (vertex,pair),value in chain.items()}
                self.assertFalse(n.squares_boundary(row));columns.append(row)
        cube_matrix=matrix(ZZ,486,324)
        for j,row in enumerate(columns):
            for i,c in row.items():cube_matrix[i,j]=c
        self.assertEqual(cube_matrix.rank(),240)
        planes=[n.plane_cycle(pair) for pair in n.AXIS_PAIRS]
        generator=matrix(ZZ,486,330)
        for j,row in enumerate(columns+planes):
            for i,c in row.items():generator[i,j]=c
        self.assertEqual(generator.rank(),246)
        # Saturation plus rank proves this subgroup is the whole free H2 kernel.
        self.assertEqual([v for v in generator.elementary_divisors() if v],[1]*246)

    def test_native_equivariance_subdivision_and_false_topological_fold(self):
        receipt=n.graph_attachment_certificate()
        self.assertEqual(receipt['equivariance']['signed_square_squares_checked'],39366)
        self.assertEqual(receipt['attached_H2']['adjoined_three_cells'],0)
        self.assertEqual(receipt['exact_checks']['erased_graph_orientation_bad_edges'],108)
        self.assertEqual(receipt['exact_checks']['erased_triangle_sign_bad_squares'],486)
        for i,j in n.AXIS_PAIRS:
            word=[i+1,j+1,-i-1,-j-1];stack=[]
            for letter in word:
                if stack and stack[-1]==-letter:stack.pop()
                else:stack.append(letter)
            self.assertEqual(stack,word) # no bouquet disk, even though chain sum zero
            self.assertEqual(sum(int(abs(x)==i+1)*(1 if x>0 else -1) for x in word),0)
        self.assertFalse(receipt['fold']['bare_bouquet']['topological_square_extension'])
        self.assertEqual(receipt['fold']['integral_cokernel_invariants'],[3]*4)
        self.assertFalse(receipt['graph_torus_identification'])


class ArbitraryDimensionHierarchy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.chart=n.IndexedHierarchy();cls.cell=n.witness_cell(cls.chart)
        cls.checked=n.closure(cls.cell);cls.oracle=Oracle()

    def test_full_independent5D_hierarchy_with_all_input_faces(self):
        for degree in range(1,6):
            points=tuple(range(degree+1))
            for cell in self.checked:
                with self.subTest(degree=degree,cell=cell):
                    actual=self.chart.H(points,cell)
                    self.assertEqual(actual,self.oracle.H(points,cell))
                    self.assertEqual(n.hom_column(lambda face:self.chart.H(points,face),degree,cell),self.oracle.residual(points,cell))
                    full_right={pair:value for pair,value in actual.items() if len(pair[1])==len(cell)}
                    self.assertEqual(full_right,self.chart.minimum_component(points,cell)[0])
        H=lambda face:self.chart.H((0,1,2,3,5),face)
        self.assertTrue(input_faces(H,self.cell))
        self.assertEqual({(len(a)-1,len(b)-1) for a,b in H(self.cell)},{(4,5),(5,4)})

    def test_honest_next5D_top_witness_and_odd_Koszul_sign(self):
        points=tuple(range(6));H=self.chart.H(points,self.cell)
        sigma=(3110,3111,3117,3153,3369,4665)
        self.assertEqual(H,{(self.cell,sigma):1})
        self.assertEqual(len(boundary(H)),12)
        self.assertEqual(boundary(H),self.chart.residual(points,self.cell))
        # Odd left degree negates all six right-factor boundary terms.
        self.assertEqual(boundary(H)[self.cell,sigma[1:]],-1)
        self.assertEqual(self.chart.minimum_component(points,self.cell)[1][0]['lift_sign'],-1)
        self.assertEqual(self.chart.recipe()['global_mesh_materialized'],0)

    def test_nonclosed_cochain_jets_lossless_chunks_and_boundary_gauge(self):
        points=tuple(range(6));function=lambda face:self.chart.H(points,face)
        sigma=next(iter(function(self.cell)))[1]
        a=n.IndexedCochain(n.coefficient_recipe(self.chart.axes,4,entries=[[n.cell_address(self.chart.axes,self.cell[1:])[1],1]]),self.chart.axes,4)
        b=n.IndexedCochain(n.coefficient_recipe(self.chart.dimensions[-1],5,entries=[[n.cell_address(self.chart.dimensions[-1],sigma)[1],1]]),self.chart.dimensions[-1],5)
        first=n.cochain_identity(function,5,self.cell,a,b)
        self.assertEqual([first[k] for k in ('boundary_value','K_da_b','K_a_db','dK')],[1,1,0,0])
        a2=n.IndexedCochain(n.coefficient_recipe(self.chart.axes,5,entries=[[n.cell_address(self.chart.axes,self.cell)[1],1]]),self.chart.axes,5)
        b2=n.IndexedCochain(n.coefficient_recipe(self.chart.dimensions[-1],4,entries=[[n.cell_address(self.chart.dimensions[-1],sigma[1:])[1],1]]),self.chart.dimensions[-1],4)
        second=n.cochain_identity(function,5,self.cell,a2,b2)
        self.assertEqual([second[k] for k in ('boundary_value','K_da_b','K_a_db','dK')],[-1,0,1,0])
        values=[(5*i+2)%11-5 for i in range(n.cell_counts(self.chart.axes)[2])]
        chunks=[[start,values[start:start+4000]] for start in range(0,len(values),4000)]
        recipe=n.coefficient_recipe(self.chart.axes,2,'chunks',chunks);envelope(recipe)
        cochain=n.IndexedCochain(recipe,self.chart.axes,2)
        self.assertEqual([cochain.at_index(i) for i in range(len(values))],values)
        for key,value in [('axes',[4]*5),('degree',3),('coefficient_count',1),('cell_order','reversed')]:
            wrong=deepcopy(recipe);wrong[key]=value
            with self.assertRaises(ValueError):n.IndexedCochain(wrong,self.chart.axes,2)
        for change in ('missing','reordered','noninteger'):
            wrong=deepcopy(recipe)
            if change=='missing':wrong['chunks'].pop()
            elif change=='reordered':wrong['chunks'].reverse()
            else:wrong['chunks'][0][1][0]=True
            with self.assertRaises(ValueError):n.IndexedCochain(wrong,self.chart.axes,2)
        with self.assertRaises(ValueError):envelope({'coefficients':values})
        # Identity covers do not force every legitimate gauge to be zero.
        identity=n.IndexedHierarchy(stages=((1,)*5,)*5)
        U=lambda face:{(self.cell,self.cell):1} if face==self.cell else {}
        changed_H4=lambda face:n.hom_column(U,5,face)
        changed_H5=lambda face:add((U(face),-1))
        for face in self.checked:
            self.assertFalse(n.hom_column(changed_H4,4,face))
            self.assertEqual(n.hom_column(changed_H5,5,face),add((changed_H4(face),-1)))
        self.assertTrue(changed_H5(self.cell))
        self.assertEqual(len(identity.recipe()['occurrences']),6)

    def test_arbitrary_merged_blocks_dimension_and_input_faces(self):
        for size in range(2,7):
            for points in combinations(range(6),size):
                if points[0]!=0:continue
                for cell in (self.cell,)+tuple(face for face,_ in faces(self.cell)):
                    self.assertEqual(self.chart.H(points,cell),self.oracle.H(points,cell))
                    self.assertEqual(n.hom_column(lambda face:self.chart.H(points,face),size-1,cell),self.oracle.residual(points,cell))
        for dimension in (1,2,3):
            stages=tuple(tuple(2 if a==axis else 1 for a in range(dimension)) for axis in reversed(range(dimension)))
            chart=n.IndexedHierarchy((3,)*dimension,stages);oracle=Oracle((3,)*dimension,stages)
            cell=n.witness_cell(chart);points=tuple(range(dimension+1))
            for face in n.closure(cell):
                self.assertEqual(chart.H(points,face),oracle.H(points,face))
                self.assertEqual(n.hom_column(lambda tau:chart.H(points,tau),dimension,face),oracle.residual(points,face))

    def test_lossless_indexed_native4D_restriction_matches_actual_mesh(self):
        axes=(3,)*4;model=old.mesh(axes)
        for degree,level in enumerate(model['cells']):
            found=set()
            self.assertEqual(n.cell_counts(axes)[degree],len(level))
            for cell in level:
                d,index=n.cell_address(axes,cell);row=n.cell_record(axes,d,index)
                self.assertEqual(tuple(row['vertices']),cell)
                self.assertEqual(tuple(tuple(p) for p in row['ordered_lifted_grid']),old.normalized_lift(model,cell))
                self.assertEqual(row['orientation_coefficient'],model['fundamental_chain'][model['indices'][degree][cell]] if degree==4 else 0)
                found.add(index)
            self.assertEqual(found,set(range(len(level))))

    def test_six_axis_orders_and_identity_repeated_occurrence_controls(self):
        words=[tuple(range(5)),tuple(reversed(range(5))),(0,2,4,1,3),(3,1,4,2,0),(1,0,4,3,2),(2,4,0,3,1)]
        for word in words:
            stages=tuple(tuple(2 if a==axis else 1 for a in range(5)) for axis in word)
            chart=n.IndexedHierarchy(stages=stages);cell=n.witness_cell(chart);points=tuple(range(6))
            self.assertEqual(len(chart.H(points,cell)),1)
            self.assertEqual(chart.H(points,cell),chart.minimum_component(points,cell)[0])
            self.assertEqual(n.hom_column(lambda face:chart.H(points,face),5,cell),chart.residual(points,cell))
        identity=n.IndexedHierarchy(stages=((1,)*5,)*6)
        self.assertEqual(len(identity.recipe()['occurrences']),7)
        for degree in range(1,7):
            points=tuple(range(degree+1))
            self.assertFalse(identity.H(points,self.cell))
            self.assertFalse(identity.residual(points,self.cell))
        repeated=n.IndexedHierarchy(stages=((2,1,1,1,1),)*5)
        self.assertFalse(repeated.minimum_component(tuple(range(6)),self.cell)[0])
        self.assertFalse(repeated.H(tuple(range(6)),self.cell))

    def test_wrong_Hom_tensor_input_face_carrier_and_index_controls(self):
        points=(0,1,2,3,5);H=lambda face:self.chart.H(points,face)
        actual=n.hom_column(H,4,self.cell)
        self.assertNotEqual(add((boundary(H(self.cell)),1),(input_faces(H,self.cell),1)),actual)
        self.assertNotEqual(boundary(H(self.cell)),actual)
        top=self.chart.H(tuple(range(6)),self.cell)
        wrong=add(*[({(face,right):value*epsilon},1) for (left,right),value in top.items() for face,epsilon in faces(left)],
                  *[({(left,face):value*epsilon},1) for (left,right),value in top.items() for face,epsilon in faces(right)])
        self.assertNotEqual(wrong,boundary(top))
        with self.assertRaises(ArithmeticError):
            self.chart.carrier_check({(self.cell,(0,1,6,36,216,1296)):1},tuple(range(6)),self.cell)
        with self.assertRaises(ValueError):n.normalized_lift((3,)*5,(0,1,3)) # incomparable Boolean vertices
        with self.assertRaises(ValueError):n.cell_record((3,)*5,5,n.cell_counts((3,)*5)[5])
        with self.assertRaises(ValueError):n.IndexedHierarchy(address_budget=1).H(tuple(range(6)),self.cell)
        with self.assertRaises(ValueError):n.IndexedHierarchy(stages=((2,)*5,)*2).lifts(0,2,self.cell)

    def test_unchanged_ingress_recipes_and_hostile_authority_rejections(self):
        for mode in n.MODES:
            packet=n.fixture(mode);envelope(packet)
            self.assertLess(len(json.dumps(packet).encode()),1000000)
            for key,value in [('coefficient','Q'),('automatic_promotions',1),('automatic_promotions',False),('address_budget',True),('authority','proved-by-digest'),('extra',0)]:
                wrong=deepcopy(packet);wrong[key]=value
                with self.subTest(mode=mode,key=key),self.assertRaises(ValueError):n.receive_packet(wrong)
            wrong=deepcopy(packet);wrong['recipe']['orientation']='reverse'
            with self.assertRaises(ValueError):n.receive_packet(wrong)
        packet=n.fixture(n.MODES[1]);packet['recipe']['occurrences'].pop()
        with self.assertRaises(ValueError):n.receive_packet(packet)
        for field in ('automatic_promotions','global_mesh_materialized'):
            packet=n.fixture(n.MODES[1]);packet['recipe'][field]=False
            with self.assertRaises(ValueError):n.receive_packet(packet)
        packet=n.fixture(n.MODES[1]);packet['recipe']['stages'][0][0]=True
        with self.assertRaises(ValueError):n.receive_packet(packet)
        with self.assertRaises(ValueError):envelope({'coefficients':[0]*933120})


if __name__=='__main__':unittest.main()
