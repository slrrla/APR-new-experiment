from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0.24, 0, 0, 0)  # Replacing u1 with u
print(qc.decompose())