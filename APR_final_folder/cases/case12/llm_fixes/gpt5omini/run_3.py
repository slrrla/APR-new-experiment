from qiskit import QuantumCircuit, Aer, execute
qc = QuantumCircuit(2, 2)
qc.h([0, 1])           # apply H to both qubits by index
qc.measure([0, 1], [0, 1])

backend = Aer.get_backend('qasm_simulator')
res = execute(qc, backend=backend, shots=1024).result()
print(res.get_counts())
