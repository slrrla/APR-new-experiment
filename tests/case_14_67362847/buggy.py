from qiskit import QuantumCircuit, Aer

qc = QuantumCircuit(2)
qc.h(0)

backend = Aer.get_backend('qasm_simulator')
result = backend.run(qc).result()
print(result.get_counts())
