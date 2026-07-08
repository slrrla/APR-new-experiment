from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0.24, 0, 0, 0)  # Using u gate instead of u1
print(qc.decompose())