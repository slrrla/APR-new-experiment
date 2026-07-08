from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)   # modern replacement for u1

print(qc)
# or, if you want a visual representation:
# print(qc.draw())