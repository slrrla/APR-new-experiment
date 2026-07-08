from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')
qc = random_circuit(3, 3)

# Execute the quantum circuit without the qobj_header parameter
test_job = execute(qc, backend=backend)

# Retrieve result
result = test_job.result()
print(result.header.to_dict())