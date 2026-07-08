from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load account and get backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Create a random quantum circuit
qc = random_circuit(3, 3)

# Execute the circuit
test_job = execute(qc, backend=backend)

# Retrieve the result
job_result = test_job.result()

# Accessing the header if needed (but now without qobj_header)
header_dict = job_result.header.to_dict()
print(header_dict)