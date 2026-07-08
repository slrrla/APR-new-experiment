from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer

# definitions
q = QuantumRegister(1, 'q')
c = ClassicalRegister(2, 'c')
qc = QuantumCircuit(q, c)

# building the circuit
qc.h(q[0])
qc.measure(q[0], c[0])

# conditional X based on measurement result
qc.x(q[0]).c_if(c, 0)

qc.measure(q[0], c[1])

circuit_drawer(qc)
