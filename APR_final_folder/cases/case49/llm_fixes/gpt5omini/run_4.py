
from qiskit import IBMQ
from qiskit.circuit.random import random_circuit
from qiskit.compiler import assemble

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')
qc = random_circuit(3, 3)

# Build a Qobj that includes the custom header, then submit that Qobj directly
qobj = assemble(qc, backend=backend, qobj_header={'test_header': 'test'})
job = backend.run(qobj)
print(job.result().header.to_dict())
