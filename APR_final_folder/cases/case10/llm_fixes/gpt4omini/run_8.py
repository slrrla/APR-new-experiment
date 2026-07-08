from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0, 0.24, 0)  # Using u gate with 0 for theta and phi, and 0.24 for lambda
print(qc.decompose())