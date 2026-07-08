from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

# Create registers and circuit
qr = QuantumRegister(16, 'qr')
cr = ClassicalRegister(16, 'cr')
qc = QuantumCircuit(qr, cr)

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

# Prepare |1> on qubit 0
qc.x(qr[0])

# Add depth padding on qubit 0
qc = pad_qid(qc, 1000, qr[0])

# Measure qubit 0
qc.measure(qr[0], cr[0])

# Simulate locally
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())