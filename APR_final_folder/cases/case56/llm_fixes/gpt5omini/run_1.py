
from qiskit.opflow import X, Z, Suzuki
from qiskit.circuit import Parameter

time = 11.0
H = (X^X^X) + (Z^Z^Z)

# numeric conversion (works already)
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

t = Parameter('t')
# after upgrading Terra, this convert will produce circuits that bind correctly
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t: time})
print(U2_t)
