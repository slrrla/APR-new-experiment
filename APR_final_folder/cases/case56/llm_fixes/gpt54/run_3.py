from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

t = Parameter('t')
time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Resolve parameter first, then convert
resolved_time = time
U = Suzuki(reps=1, order=1).convert(resolved_time * H)
print(U)
