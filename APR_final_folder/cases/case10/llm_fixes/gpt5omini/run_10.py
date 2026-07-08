
from qiskit import QuantumCircuit
qc = QuantumCircuit(1)
qc.rz(0.24, 0)
print(qc.decompose())
