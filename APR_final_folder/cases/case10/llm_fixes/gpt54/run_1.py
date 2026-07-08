from qiskit import QuantumCircuit, transpile

qc = QuantumCircuit(1)
qc.p(0.24, 0)

tqc = transpile(qc, basis_gates=['u', 'cx'])
print(tqc)
