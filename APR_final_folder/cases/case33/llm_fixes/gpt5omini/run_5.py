
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit

q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c[0], 0)   # correct conditional API usage
qc.measure(q[0], c[1])

qc.draw()  # or, if you prefer circuit_drawer: from qiskit.visualization import circuit_drawer; circuit_drawer(qc)
