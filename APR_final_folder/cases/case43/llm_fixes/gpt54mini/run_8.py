from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)   # single-qubit identity gate
    return circuit

# Create a 1-qubit circuit with 1 classical bit
qc = QuantumCircuit(1, 1)

qc.x(0)
qc = pad_qid(qc, 1000, 0)
qc.measure(0, 0)

# Run on local simulator
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())