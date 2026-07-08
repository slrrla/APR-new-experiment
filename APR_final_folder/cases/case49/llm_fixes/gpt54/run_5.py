from qiskit import IBMQ, transpile, assemble
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)
tqc = transpile(qc, backend=backend)

qobj = assemble(
    tqc,
    backend=backend,
    qobj_header={'test_header': 'test'}
)

print(qobj.header.to_dict())

job = backend.run(qobj)
result = job.result()
