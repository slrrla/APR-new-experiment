
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

t = Parameter('t')
# Put the operator on the left so __mul__ is used instead of __rmul__
U2 = Suzuki(1, order=1).convert(H * t)
U2_t = U2.bind_parameters({t: time})
print(U2_t)
