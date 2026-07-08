from qiskit.opflow import X, Z, Suzuki, I
from qiskit.circuit import Parameter

time = 11.0
H = (X.tensor(X).tensor(X)) + (Z.tensor(Z).tensor(Z))  # Corrected tensor product
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

t = Parameter('t')
U2 = Suzuki(1, order=1).convert(t * H)
U2_t = U2.bind_parameters({t: time})
print(U2_t)