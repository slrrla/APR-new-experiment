from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.x(0)  # old assumption
qc.measure_all()

print(qc)
