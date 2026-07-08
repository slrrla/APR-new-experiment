
from qiskit import IBMQ, assemble
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)

# Assemble a Qobj and include the header, then submit the Qobj directly.
qobj = assemble(qc, backend=backend, qobj_header={'test_header': 'test'})
job = backend.run(qobj)

print(job.result().header.to_dict())
