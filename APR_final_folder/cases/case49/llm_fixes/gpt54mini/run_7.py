from qiskit import IBMQ, execute
from qiskit.circuit.random import random_circuit

# Load account and backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Create circuit and attach metadata to the circuit itself
qc = random_circuit(3, 3)
qc.metadata = {"test_header": "test"}

# Execute the circuit
test_job = execute(qc, backend=backend)

# Retrieve results
result = test_job.result()

# Access circuit metadata from the submitted experiment data
# (Result stores per-experiment data; metadata is not in result.header for this use case)
print(result.results[0].header.to_dict())