
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.visualization import circuit_drawer

q = QuantumRegister(1)
c = ClassicalRegister(2)
qc = QuantumCircuit(q, c)

qc.h(q[0])                     # apply H to the single qubit
qc.measure(q[0], c[0])         # measure into classical bit c[0]
qc.x(q[0]).c_if(c[0], 0)       # apply X conditioned on classical bit c[0] == 0
qc.measure(q[0], c[1])         # measure again into c[1]

circuit_drawer(qc)
