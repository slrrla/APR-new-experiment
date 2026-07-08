from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u(0.24, 0, 0, 0)  # u1(0.24) is replaced by u(0.24, 0, 0)
print(qc.decompose())