
from qiskit import IBMQ, transpile
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')

# create a circuit
qc = random_circuit(3, 3)

# transpile for the backend
tqc = transpile(qc, backend=backend)

# submit using backend.run and attach metadata (the modern way to send arbitrary header info)
job = backend.run(tqc, metadata={'test_header': 'test'}, shots=1024)

# wait for result and inspect job metadata
res = job.result()
# job metadata is available on the job object (not necessarily inside result().header)
print("job.metadata():", job.metadata())
print("job.result().to_dict() header/fields:", res.to_dict().get('header'))
