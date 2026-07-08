
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])

# apply X conditioned on the classical register c == 0 (i.e. measured bit was 0)
qc.x(q[0]).c_if(c, 0)

qc.measure(q[0], c[1])

# draw circuit
qc.draw()
