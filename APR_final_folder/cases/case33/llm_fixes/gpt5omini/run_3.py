
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer  # optional; or use qc.draw()

q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])

# apply X conditioned on the classical bit c[0] == 0
qc.x(q[0]).c_if(c[0], 0)

qc.measure(q[0], c[1])

# draw the circuit (or use qc.draw())
circuit_drawer(qc)
