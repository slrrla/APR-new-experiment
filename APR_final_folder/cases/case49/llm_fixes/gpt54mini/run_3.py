from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)
qc.measure_all()

qc.header = {'test_header': 'test'}

test_job = execute(qc, backend=backend)
result = test_job.result()

# Access the experiment header, not result().header
experiment_header = result.results[0].header.to_dict()
print(experiment_header)
