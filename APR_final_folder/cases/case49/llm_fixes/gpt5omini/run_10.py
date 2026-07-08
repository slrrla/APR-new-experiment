
from qiskit import IBMQ, transpile
from qiskit.circuit.random import random_circuit

provider = IBMQ.load_account()
backend = provider.get_backend('ibmq_qasm_simulator')
qc = random_circuit(3, 3)

# Transpile for the target backend then submit with provider-supported metadata
transpiled_qc = transpile(qc, backend=backend)
job = backend.run(transpiled_qc, job_name="test_job", metadata={"test_header": "test"})

# The metadata will be preserved by the provider; inspect the returned header/metadata
print(job.result().header.to_dict())
