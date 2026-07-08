
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)

# Build a mapping from the circuit's actual Parameter(s) to the numeric value
# (here we assume a single global parameter; if more, map each accordingly)
circuit_params = list(U2.parameters)
param_map = {p: time for p in circuit_params}  # or match by p.name if you prefer

# Bind using the circuit's Parameter objects
U2_t = U2.bind_parameters(param_map)
print(U2_t)
