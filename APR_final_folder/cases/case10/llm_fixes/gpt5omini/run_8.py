
from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)          # use Phase gate instead of removed u1
print(qc.decompose())
