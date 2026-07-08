from qiskit import QuantumCircuit, Aer, transpile
from qiskit.providers.aer import AerSimulator

n_qubits = 5
qc_list = []

# Create a single QuantumCircuit with necessary registers
qr = QuantumRegister(n_qubits)
cr = ClassicalRegister(n_qubits)
qc = QuantumCircuit(qr, cr)

# Apply X gates to each qubit and measure
for i in range(n_qubits):
    qc.x(qr[i])

qc.measure(qr, cr)
qc_list.append(qc)

# Use AerSimulator as the backend
backend = AerSimulator()
qobj = transpile(qc_list[0], backend)
job = backend.run(qobj)

# Collect results
result = job.result()
counts = result.get_counts(qc)
print(counts)