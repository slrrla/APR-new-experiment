from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer

# definitions
q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])
qc.x(q[0]).c_if(c, 0)
qc.measure(q[0], c[1])

circuit_drawer(qc)
