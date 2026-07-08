test_job = execute(
    qc,
    qobj_header={
        'test_header': 'test'
    },
    backend=backend
)

test_job.result().header.to_dict()


from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load provider/backend
provider = IBMQ.load_account()
backend = provider.get_backend("ibmq_qasm_simulator")

# Build circuit
qc = random_circuit(3, 3, measure=True)

# Store custom metadata on the circuit instead of relying on qobj_header
qc.metadata = {"test_header": "test"}

# Execute
job = execute(qc, backend=backend)

# Retrieve result
result = job.result()

# Access experiment-level header/metadata if needed
exp_result = result.results[0]

# Print available returned structures
print("Experiment header:", exp_result.header.to_dict())

# Circuit metadata is not guaranteed to be echoed back by all backends/results,
# so keep authoritative metadata in your application as well.
print("Original circuit metadata:", qc.metadata)


from qiskit import IBMQ, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend("ibmq_qasm_simulator")

qc = random_circuit(3, 3, measure=True)
custom_metadata = {"test_header": "test"}

job = execute(qc, backend=backend)
result = job.result()

print("Custom metadata:", custom_metadata)
print("Counts:", result.get_counts())