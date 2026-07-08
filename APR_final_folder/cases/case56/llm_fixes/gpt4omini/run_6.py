from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter
from qiskit.quantum_info import Operator

time = 11.0
H = (X.tensor(X).tensor(X)) + (Z.tensor(Z).tensor(Z))  # Corrected to use tensor
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t: time})
print(U2_t)