from qiskit.opflow import CX, Z, PauliSumOp
from qiskit.circuit import Parameter
from qiskit.quantum_info import Operator
from qiskit.opflow import Suzuki

# Define the Hamiltonian using PauliSumOp for proper support in Qiskit
H = PauliSumOp.from_list([('XXX', 1.0), ('ZZZ', 1.0)])

time = 11.0
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t: time})
print(U2_t)