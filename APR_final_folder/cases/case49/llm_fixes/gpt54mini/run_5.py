from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)
qc.measure_all()

# Attach metadata to the circuit instead of relying on qobj_header
qc.metadata = {'test_header': 'test'}

test_job = execute(qc, backend=backend)
result = test_job.result()

# Retrieve circuit metadata from the experiment result if supported
print(result.results[0].header.to_dict())
