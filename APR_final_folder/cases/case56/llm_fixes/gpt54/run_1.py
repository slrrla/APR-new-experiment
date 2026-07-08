from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

t = Parameter('t')
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

def build_evolution(t_value):
    return Suzuki(reps=1, order=1).convert(t_value * H)

U2_t = build_evolution(11.0)
print(U2_t)
