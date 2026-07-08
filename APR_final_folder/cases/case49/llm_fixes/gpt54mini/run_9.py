from qiskit import IBMQ, QuantumCircuit, execute, transpile
from qiskit.circuit.random import random_circuit

# Load account and backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Create a random circuit and add measurements
qc = random_circuit(3, 3)
qc.measure_all()

# Attach custom metadata to the circuit if needed
qc.metadata = {"test_header": "test"}

# Transpile for the target backend
tqc = transpile(qc, backend)

# Execute
job = execute(tqc, backend=backend, shots=1024)

result = job.result()

# Access counts or circuit metadata
print(result.get_counts())
print(tqc.metadata)