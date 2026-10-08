"""Fresh-read, pure exact dual-port certificates for three changed receivers."""
import json
from fractions import Fraction

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix
from theory310_metric import matrix_vector, rational_rank


PACKET_SHA256 = 'd868d80f509f008723eadeb25af23b3f817be1bbca854bd684009b64b41ac3e8'
RECEIVERS = {'native_scaled_metric':21, 'native_one_mass_changed':21,
             'coupled_scaled_receiver':22}


def load_checked():
    path = ROOT/'theory311-metric.json'
    if file_sha(path) != PACKET_SHA256:
        raise ValueError('Theory311 metric packet byte digest mismatch')
    packet = json.loads(path.read_text())
    for source in packet['sources']+[packet['producer']]:
        if file_sha(ROOT/source['path']) != source['sha256']:
            raise ValueError('pinned metric dependency changed: '+source['path'])
    return packet


def unpack(value):
    if 'denominator' in value:
        return [[Fraction(x,value['denominator']) for x in row]
                for row in unpack_matrix(value['numerator'])]
    return [[Fraction(x) for x in row] for row in unpack_matrix(value)]


def inverse(A):
    n = len(A)
    B = [list(row)+[Fraction(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        pivot = next(i for i in range(j,n) if B[i][j])
        B[j],B[pivot] = B[pivot],B[j]
        c = B[j][j]
        B[j] = [x/c for x in B[j]]
        for i in range(n):
            if i != j:
                c = B[i][j]
                B[i] = [a-c*b for a,b in zip(B[i],B[j])]
    return [row[n:] for row in B]


def changed_receiver_port_certificate(request):
    """Closed schema; explicit integer dual ports, no proposed promotions."""
    if (type(request) is not dict or set(request) != {'coefficient','receiver','ports'}
            or request['coefficient'] != 'Z' or type(request['receiver']) is not str
            or request['receiver'] not in RECEIVERS
            or type(request['ports']) is not list or not 1 <= len(request['ports']) <= 4):
        raise ValueError('Z, a named changed receiver, and1..4 literal integer dual ports required')
    n = RECEIVERS[request['receiver']]
    if any(type(port) is not list or len(port) != n or
           any(type(x) is not int or abs(x)>8 for x in port) for port in request['ports']):
        raise ValueError('literal integer dual ports in -8..8 of the named receiver dimension required')
    packet = load_checked()
    record = packet['receiver_packets'][request['receiver']]
    m = {k:unpack(v) for k,v in record['matrices'].items()}
    r,h = record['observed_rank'],record['hidden_rank']
    Gh,Kh = [ [row[r:] for row in m[key][r:]] for key in ('Gsplit','Ksplit') ]
    Gi = inverse(Gh)
    L = [[sum(a*b for a,b in zip(row,col)) for col in zip(*Kh)] for row in Gi]
    rows,all_columns = [],[]
    for port in request['ports']:
        coords = matrix_vector(m['ambient_dual_split_basis'],port)
        native = matrix_vector(m['F'],coords)
        dual = matrix_vector(list(map(list,zip(*m['F']))),port)
        ambient = matrix_vector(m['ambient_smith_U'],port)
        ambient_labels = [int(ambient[i])%int(m['ambient_smith_D'][i][i])
                          for i in range(n) if m['ambient_smith_D'][i][i] != 1]
        integral = all(x.denominator == 1 for x in native)
        labels = None
        if integral:
            smith = matrix_vector(m['smith_U'],native)
            labels = [int(smith[i])%int(m['smith_D'][i][i])
                      for i in range(n) if m['smith_D'][i][i] != 1]
        current,columns = coords[r:],[]
        for _ in range(h):
            columns.append(current)
            current = matrix_vector(L,current)
        all_columns.extend(columns)
        rows.append(dict(port=port,split_dual_load=list(map(str,dual)),
                         raised_native_state=list(map(str,native)),
                         raised_split_state=list(map(str,coords)),
                         ambient_discriminant_labels=ambient_labels,
                         native_integral_state=integral,native_gluing_labels=labels,
                         hidden_dimensions_opened=rational_rank(list(map(list,zip(*columns))))))
    rank = rational_rank(list(map(list,zip(*all_columns))))
    return dict(schema='Theory311ChangedMetricDualPorts-v1',coefficient='Z',
                receiver=request['receiver'],receiver_sha256=PACKET_SHA256,ports=rows,
                native_state_dimension=n,original_observed_dimension=r,
                hidden_dimensions_opened_jointly=rank,hidden_dimensions_remaining=h-rank,
                total_observed_dimension=r+rank,full_hidden_sidecar_retained=True,
                ambient_discriminant_correction_retained=True,automatic_promotions=0)
