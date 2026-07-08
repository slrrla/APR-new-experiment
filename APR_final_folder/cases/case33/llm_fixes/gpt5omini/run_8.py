
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
# apply X conditioned on the value of the first classical bit being 0
qc.x(q[0]).c_if(c[0], 0)
qc.measure(q[0], c[1])

# show the circuit (textual)
print(qc.draw(output='text'))
