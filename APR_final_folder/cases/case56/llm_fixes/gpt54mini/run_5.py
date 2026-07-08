from qiskit.opflow import X, Z, Suzuki, StateFn, PauliTrotterEvolution
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Parameter-free evolution
U1 = PauliTrotterEvolution(trotter_mode=Suzuki(order=1)).convert((time * H).exp_i())
print(U1)

# Parameterized evolution
t = Parameter('t')
U2 = PauliTrotterEvolution(trotter_mode=Suzuki(order=1)).convert((t * H).exp_i())
U2_t = U2.bind_parameters({t: time})
print(U2_t)
