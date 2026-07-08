
from qiskit import IBMQ
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)

# submit with metadata instead of qobj_header
job = backend.run(qc, shots=1024, metadata={'test_header': 'test'})

print(job.result().header.to_dict())
