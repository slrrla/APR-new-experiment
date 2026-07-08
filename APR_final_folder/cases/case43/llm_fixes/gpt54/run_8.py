from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

# Build a 1-qubit circuit; no need for 16 qubits unless your experiment specifically requires them
qr = QuantumRegister(1, "qr")
cr = ClassicalRegister(1, "cr")
qc = QuantumCircuit(qr, cr)

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

qc.x(qr[0])
pad_qid(qc, 1000, qr[0])
qc.measure(qr[0], cr[0])

# Local simulation
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())