from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def pad_qid(circuit, n, qubit):
    # Use barriers to separate repeated idle sections
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

# Create a circuit with one qubit and one classical bit
qc = QuantumCircuit(1, 1)

# Prepare |1>
qc.x(0)

# Pad with repeated identity operations on qubit 0
qc = pad_qid(qc, 1000, 0)

# Measure
qc.measure(0, 0)

# Simulate
backend = AerSimulator()
compiled = transpile(qc, backend)
result = backend.run(compiled, shots=8192).result()

print(result.get_counts())