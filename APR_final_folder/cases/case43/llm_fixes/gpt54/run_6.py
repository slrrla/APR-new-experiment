from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# Build a 1-qubit, 1-classical-bit circuit
qc = QuantumCircuit(1, 1)

def pad_qid(circuit, n, qubit_index=0):
    for _ in range(n):
        circuit.barrier(qubit_index)
        circuit.id(qubit_index)
    return circuit

qc.x(0)
pad_qid(qc, 1000, 0)
qc.measure(0, 0)

# Simulate locally
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=8192).result()

print(result.get_counts())


from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService

qc = QuantumCircuit(1, 1)

def pad_qid(circuit, n, qubit_index=0):
    for _ in range(n):
        circuit.barrier(qubit_index)
        circuit.id(qubit_index)
    return circuit

qc.x(0)
pad_qid(qc, 1000, 0)
qc.measure(0, 0)

# Assumes you have already saved your IBM Quantum account
service = QiskitRuntimeService()
backend = service.least_busy(simulator=False, operational=True)

tqc = transpile(qc, backend)
job = backend.run(tqc, shots=8192)
result = job.result()

print(result.get_counts())