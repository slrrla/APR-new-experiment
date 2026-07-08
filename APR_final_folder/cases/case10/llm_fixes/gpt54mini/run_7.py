from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.p(0.24, 0)

print(qc.decompose())


from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u1(0.24, 0)

print(qc.decompose())