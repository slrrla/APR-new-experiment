def pad_QId(circuit,N,qr):
    for ii in range(N): 
        circuit.barrier(qr)
        circuit.iden(qr)


qc = pad_QId(qc, 1000, qr[0])


from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

# Only 1 qubit is needed for this circuit
qc = QuantumCircuit(1, 1)

qc.x(0)
pad_qid(qc, 1000, 0)
qc.measure(0, 0)

# Run on simulator
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())


from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

qc = QuantumCircuit(1, 1)
qc.x(0)
pad_qid(qc, 1000, 0)
qc.measure(0, 0)

service = QiskitRuntimeService()  # requires prior account setup
backend = service.least_busy(simulator=False, operational=True)

tqc = transpile(qc, backend=backend)
job = backend.run(tqc, shots=8192)
result = job.result()

print(result.get_counts())