from qiskit import QuantumCircuit, transpile
from qiskit_ibm_runtime import QiskitRuntimeService

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

# Build a 1-qubit circuit; only one qubit is needed for this program
qc = QuantumCircuit(1, 1)
qc.x(0)
pad_qid(qc, 1000, 0)
qc.measure(0, 0)

# Load IBM Quantum account
# Make sure you have previously saved credentials, e.g.:
# QiskitRuntimeService.save_account(channel="ibm_quantum", token="YOUR_TOKEN", overwrite=True)
service = QiskitRuntimeService(channel="ibm_quantum")

# Choose an available backend dynamically
backend = service.least_busy(simulator=False, operational=True)

# Transpile and run
transpiled = transpile(qc, backend=backend)
job = backend.run(transpiled, shots=8192)
result = job.result()

print(result.get_counts())


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def pad_qid(circuit, n, qubit):
    for _ in range(n):
        circuit.barrier(qubit)
        circuit.id(qubit)
    return circuit

qc = QuantumCircuit(1, 1)
qc.x(0)
pad_qid(qc, 1000, 0)
qc.measure(0, 0)

sim = AerSimulator()
result = sim.run(qc, shots=8192).result()
print(result.get_counts())