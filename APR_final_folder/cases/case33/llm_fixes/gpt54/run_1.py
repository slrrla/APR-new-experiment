from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer

q = QuantumRegister(1, 'q')
c0 = ClassicalRegister(1, 'c0')
c1 = ClassicalRegister(1, 'c1')
qc = QuantumCircuit(q, c0, c1)

qc.h(q[0])
qc.measure(q[0], c0[0])
qc.x(q[0]).c_if(c0, 0)
qc.measure(q[0], c1[0])

circuit_drawer(qc)
