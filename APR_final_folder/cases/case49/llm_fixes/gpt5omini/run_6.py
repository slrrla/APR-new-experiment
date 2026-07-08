
from qiskit import IBMQ
from qiskit.circuit.random import random_circuit
from qiskit.compiler import transpile, assemble

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)

# Transpile for the target backend, then assemble a Qobj with the desired header
tqc = transpile(qc, backend=backend)
qobj = assemble(tqc, backend=backend, qobj_header={'test_header': 'test'})

# Submit the assembled Qobj to the backend so the header is preserved
job = backend.run(qobj)
print(job.result().header.to_dict())
