
from qiskit.opflow import X, Z, Suzuki, CircuitOp
from qiskit.circuit import Parameter

time = 11.0
H = (X ^ X ^ X) + (Z ^ Z ^ Z)

# parameter-free conversion works as before
U1 = Suzuki(1, order=1).convert(time * H)
print(U1)

# parameterized conversion
t = Parameter('t')
U2_op = Suzuki(1, order=1).convert(t * H)

# get the underlying QuantumCircuit and bind parameters there
qc = U2_op.primitive               # the QuantumCircuit inside the CircuitOp
qc_bound = qc.bind_parameters({t: time})

# if you need an opflow operator again, wrap the bound circuit
U2_t = CircuitOp(qc_bound)
print(U2_t)
