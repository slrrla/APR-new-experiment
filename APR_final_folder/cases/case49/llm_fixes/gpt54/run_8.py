from qiskit import IBMQ, QuantumCircuit, transpile, assemble
from qiskit.circuit.random import random_circuit

# Load IBMQ account and backend
provider = IBMQ.load_account()
backend = provider.get_backend("ibmq_qasm_simulator")

# Build circuit
qc = random_circuit(3, 3)

# Transpile and assemble explicitly so the qobj can be inspected
tqc = transpile(qc, backend=backend)
qobj = assemble(
    tqc,
    backend=backend,
    qobj_header={"test_header": "test"}
)

# Verify the custom header exists in the submitted qobj
print(qobj.header.to_dict())

# Submit the job
job = backend.run(qobj)
result = job.result()

# Access normal result data instead of assuming custom qobj_header is in result.header
print(result.to_dict())


from qiskit import IBMQ, transpile
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend("ibmq_qasm_simulator")

qc = random_circuit(3, 3)
qc.metadata = {"test_header": "test"}

tqc = transpile(qc, backend=backend)
job = backend.run(tqc)
result = job.result()

print("Circuit metadata:", qc.metadata)
print("Result obtained successfully.")