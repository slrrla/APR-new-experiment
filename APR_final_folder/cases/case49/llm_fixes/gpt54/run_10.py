test_job = execute(qc, qobj_header={'test_header': 'test'}, backend=backend)
test_job.result().header.to_dict()


from qiskit import IBMQ, QuantumCircuit, transpile, assemble
from qiskit.circuit.random import random_circuit

# Load provider/backend
provider = IBMQ.load_account()
backend = provider.get_backend("ibmq_qasm_simulator")

# Build circuit
qc = random_circuit(3, 3, measure=True)

# Transpile and assemble explicitly so the qobj_header can be inspected correctly
tqc = transpile(qc, backend=backend)
qobj = assemble(
    tqc,
    backend=backend,
    qobj_header={"test_header": "test"}
)

# Verify the header on the assembled qobj
print(qobj.header.to_dict())   # contains {"test_header": "test"}

# Submit the job
job = backend.run(qobj)
result = job.result()

# Use result for execution data, not for recovering qobj_header
print(result.to_dict().keys())
print(result.get_counts())