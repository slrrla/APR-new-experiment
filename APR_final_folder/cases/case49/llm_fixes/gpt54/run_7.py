from qiskit import IBMQ, QuantumCircuit
from qiskit.circuit.random import random_circuit
from qiskit.compiler import assemble

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3, measure=True)

# Build the Qobj explicitly so the custom header is attached where expected
qobj = assemble(
    qc,
    backend=backend,
    qobj_header={'test_header': 'test'}
)

# Submit the assembled job
job = backend.run(qobj)
result = job.result()

# Read the custom header from the Qobj, not from result().header
print(qobj.header.to_dict())

# Optional: still inspect the result object if needed
print(result.to_dict().keys())