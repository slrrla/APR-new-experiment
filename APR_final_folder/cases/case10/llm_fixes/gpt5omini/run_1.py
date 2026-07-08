
from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)      # use p (phase) gate instead of deprecated u1
print(qc.decompose())
