from qiskit import IBMQ, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)

job = execute(
    qc,
    backend=backend,
    qobj_header={'test_header': 'test'}
)

result = job.result()

# Access the first experiment's header
experiment_header = result.results[0].header
print(experiment_header.to_dict())
