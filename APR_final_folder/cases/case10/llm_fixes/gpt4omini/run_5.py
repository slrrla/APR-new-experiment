from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0.24, 0, 0, 0)  # Using u(theta, phi, lambda) with lambda set to 0
print(qc.decompose())