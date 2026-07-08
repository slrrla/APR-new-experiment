from qiskit import IBMQ, execute
from qiskit.circuit.random import random_circuit

# Load account and backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Build a random circuit
qc = random_circuit(3, 3)

# Attach metadata to the circuit itself if you want to preserve custom info
qc.metadata = {'test_header': 'test'}

# Execute the circuit
test_job = execute(qc, backend=backend)

# Get the result
result = test_job.result()

# Access experiment metadata/header from the result correctly
# (the exact location depends on the backend and Terra version)
try:
    print(result.results[0].header.to_dict())
except Exception:
    print(result.to_dict())