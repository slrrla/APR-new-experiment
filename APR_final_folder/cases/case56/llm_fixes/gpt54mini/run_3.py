from qiskit.opflow import X, Z
from qiskit.circuit import Parameter
from qiskit.opflow.evolutions import SuzukiEvolution
from qiskit.opflow import PauliTrotterEvolution

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric time
U1 = SuzukiEvolution(reps=1).convert(time * H)
print(U1)

# Parameterized time
t = Parameter('t')
U2 = SuzukiEvolution(reps=1).convert(t * H)
U2_t = U2.assign_parameters({t: time})
print(U2_t)
