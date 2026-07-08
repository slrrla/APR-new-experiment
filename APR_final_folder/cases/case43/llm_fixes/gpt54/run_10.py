def pad_QId(circuit,N,qr):
    for ii in range(N): 
        circuit.barrier(qr)
        circuit.iden(qr)


qc = pad_QId(qc, 1000, qr[0])


qp.execute(... backend='ibmqx5')


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

# Create registers
qr = QuantumRegister(1, "qr")
cr = ClassicalRegister(1, "cr")
qc = QuantumCircuit(qr, cr)

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)   # modern name for identity gate
    return circuit

# Prepare |1>
qc.x(qr[0])

# Add many identity gates to the same qubit
pad_qid(qc, 1000, qr[0])

# Measure
qc.measure(qr[0], cr[0])

# Run on simulator
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())