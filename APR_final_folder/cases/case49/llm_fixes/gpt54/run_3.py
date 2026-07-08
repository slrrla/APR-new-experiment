from qiskit import IBMQ, QuantumCircuit
from qiskit.circuit.random import random_circuit
from qiskit.compiler import assemble

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')
qc = random_circuit(3, 3)

qobj = assemble(
    qc,
    backend=backend,
    qobj_header={'test_header': 'test'}
)

# Inspect the submitted header directly
print(qobj.header.to_dict())

job = backend.run(qobj)
result = job.result()

# Use result data normally, but do not expect qobj_header in result.header
print(result.to_dict())
