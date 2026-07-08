
from qiskit import Aer
from qiskit.compiler import assemble
from qiskit.circuit.random import random_circuit

backend = Aer.get_backend('qasm_simulator')
qc = random_circuit(3, 3)

qobj = assemble(qc, backend=backend, qobj_header={'test_header': 'test'})
job = backend.run(qobj)
print(job.result().header.to_dict())
