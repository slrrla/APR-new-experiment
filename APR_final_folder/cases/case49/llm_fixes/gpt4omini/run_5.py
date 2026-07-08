from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load account and get backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Create a random quantum circuit
qc = random_circuit(3, 3)

# Execute the circuit with appropriate parameters
test_job = execute(qc, backend=backend, shots=1024)

# Retrieve and display results
result = test_job.result()
print(result.header.to_dict())