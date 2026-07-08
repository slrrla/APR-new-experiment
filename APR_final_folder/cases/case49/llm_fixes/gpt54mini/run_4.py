from qiskit import IBMQ, execute
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

qc = random_circuit(3, 3)
qc.measure_all()
qc.metadata = {'test_header': 'test'}

job = execute(qc, backend=backend)
result = job.result()

print(qc.metadata)
print(result.to_dict())
