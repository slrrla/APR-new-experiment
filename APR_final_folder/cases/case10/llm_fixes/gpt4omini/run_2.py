from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
# Replace u1 with u (theta=0.24, phi=0, lambda=0)
qc.u(0.24, 0, 0, 0)  # Using u with theta=0.24, phi=0, lambda=0
print(qc.decompose())