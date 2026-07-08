from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

# Create circuit with 16 qubits and 16 classical bits
qc = QuantumCircuit(16, 16)

# Apply X to qubit 0
qc.x(0)

# Add padding on qubit 0
qc = pad_qid(qc, 1000, 0)

# Measure qubit 0 into classical bit 0
qc.measure(0, 0)

# Run on a simulator
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())