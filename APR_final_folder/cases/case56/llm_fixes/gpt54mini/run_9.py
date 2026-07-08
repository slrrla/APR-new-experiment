from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# Numeric time: convert directly
U1 = Suzuki(order=1).convert(time * H)
print(U1)

# Symbolic parameter: bind before conversion
t = Parameter('t')
U2_param = t * H
U2 = Suzuki(order=1).convert(U2_param.bind_parameters({t: time}))
print(U2)