from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')
qc = random_circuit(3, 3)

# Execute the quantum circuit without qobj_header
test_job = execute(qc, backend=backend)

# Retrieve and process the job result
result = test_job.result()
print(result.header.to_dict())