from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

t = Parameter("t")
time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

expr = t * H
bound_expr = expr.bind_parameters({t: time})
U = Suzuki(reps=1, order=1).convert(bound_expr)
print(U)
