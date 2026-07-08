
from qiskit import IBMQ
from qiskit.circuit.random import random_circuit
from qiskit.compiler import transpile, assemble

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)

# Transpile for the target backend first
t_qc = transpile(qc, backend=backend)

# Assemble a Qobj and include the qobj_header
qobj = assemble(t_qc, backend=backend, qobj_header={'test_header': 'test'})

# Submit the assembled Qobj to the backend
job = backend.run(qobj)

# Inspect header
print(job.result().header.to_dict())
