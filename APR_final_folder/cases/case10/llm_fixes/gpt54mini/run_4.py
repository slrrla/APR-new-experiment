from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0, 0, 0.24, 0)
print(qc.decompose())
