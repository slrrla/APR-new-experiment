from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load IBMQ account and get the backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Create a random quantum circuit
qc = random_circuit(3, 3)

# Execute the circuit on the backend
test_job = execute(qc, backend=backend)

# Retrieve the result and convert header to dictionary
result_header = test_job.result().header.to_dict()
print(result_header)