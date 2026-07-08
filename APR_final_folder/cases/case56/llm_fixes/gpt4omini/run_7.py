from qiskit.opflow import X, Z, I, PauliSumOp
from qiskit.circuit import Parameter
from qiskit.opflow import Suzuki

time = 11.0
H = PauliSumOp.from_list([('XXX', 1.0), ('ZZZ', 1.0)])  # Using PauliSumOp to define the Hamiltonian
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t: time})
print(U2_t)