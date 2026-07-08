
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# numeric (no parameter) — works
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

# parameterized symbol t: bind BEFORE convert (workaround)
t = Parameter('t')
param_op = t * H

# bind the parameter to a numeric value before conversion
bound_op = param_op.bind_parameters({t: time})   # bind before convert
U2 = Suzuki(1, order=1).convert(bound_op)
print(U2)
