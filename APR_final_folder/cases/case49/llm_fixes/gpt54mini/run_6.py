from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load account and backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Build a random circuit
qc = random_circuit(3, 3)

# Attach metadata to the circuit instead of relying on qobj_header
qc.metadata = {'test_header': 'test'}

# Execute
job = execute(qc, backend=backend)

# Access the circuit metadata from the experiment result header
result = job.result()
experiment_header = result.results[0].header.to_dict()

print(experiment_header)