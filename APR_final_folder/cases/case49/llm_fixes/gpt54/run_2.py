from qiskit import IBMQ, QuantumCircuit
from qiskit.circuit.random import random_circuit
from qiskit.compiler import transpile, assemble

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')
qc = random_circuit(3, 3)

tqc = transpile(qc, backend)
qobj = assemble(
    tqc,
    backend=backend,
    qobj_header={
        'test_header': 'test'
    }
)

print(qobj.header.to_dict())

job = backend.run(qobj)
result = job.result()
print(result.to_dict())
