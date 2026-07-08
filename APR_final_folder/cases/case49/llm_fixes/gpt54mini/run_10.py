from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load account and backend
provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# Build a circuit and ensure it is measurable for execution
qc = random_circuit(3, 3)
qc.measure_all()

# Execute with a qobj header
test_job = execute(
    qc,
    backend=backend,
    qobj_header={'test_header': 'test'}
)

result = test_job.result()

# Access experiment header from the first experiment result
experiment_header = result.results[0].header.to_dict()
print(experiment_header)

# If you need to inspect the overall result object:
print(result.get_counts())