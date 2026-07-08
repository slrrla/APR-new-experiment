from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load IBMQ account
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Generate a random quantum circuit
qc = random_circuit(3, 3)

# Execute the quantum circuit
test_job = execute(
    qc,
    backend=backend,
    shots=1024  # Specify the number of shots for the execution
)

# Access the results
result = test_job.result()
print(result.header.to_dict())