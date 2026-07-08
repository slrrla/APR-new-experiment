test_job = execute(
    qc,
    qobj_header={'test_header': 'test'},
    backend=backend
)

test_job.result().header.to_dict()


from qiskit import IBMQ, QuantumCircuit, execute
from qiskit.circuit.random import random_circuit

# Load provider/backend
provider = IBMQ.load_account()
backend = provider.get_backend("ibmq_qasm_simulator")

# Build circuit
qc = random_circuit(3, 3)

# Attach user metadata to the circuit instead of relying on qobj_header
qc.metadata = {"test_header": "test"}

# Execute
job = execute(qc, backend=backend)

# Get result
result = job.result()

# Retrieve experiment-level metadata/header information
# For a single circuit, use results[0]
exp_result = result.results[0]

# Safely inspect available fields
print("Experiment result keys:", exp_result.to_dict().keys())

# Depending on backend/version, metadata may be present in header or metadata-like fields
exp_dict = exp_result.to_dict()

if "header" in exp_dict and "metadata" in exp_dict["header"]:
    print(exp_dict["header"]["metadata"])
elif "header" in exp_dict:
    print(exp_dict["header"])
else:
    print("No experiment header metadata found.")