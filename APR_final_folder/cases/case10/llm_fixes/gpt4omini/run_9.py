from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0.24, 0, 0, 0)  # Using u gate with theta=0.24, phi=0, lambda=0
print(qc.decompose())