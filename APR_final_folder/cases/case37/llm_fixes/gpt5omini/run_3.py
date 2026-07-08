
from qiskit import QuantumCircuit, Aer, transpile
import time

n_qubits = 5

# build circuits
qc_list = []
for i in range(n_qubits):
    qc = QuantumCircuit(n_qubits, n_qubits)
    qc.x(i)                    # flip qubit i
    qc.measure(range(n_qubits), range(n_qubits))
    qc_list.append(qc)

backend = Aer.get_backend('qasm_simulator')

# transpile circuits for this backend
tcs = transpile(qc_list, backend=backend)

# submit jobs (one job per circuit)
job_list = [backend.run(tc) for tc in tcs]

# poll safely: iterate over a copy of the list to allow removals
while job_list:
    for job in job_list[:]:            # iterate over a shallow copy
        if job.done():                 # job.done() is the simplest test
            job_list.remove(job)
            print(job.result().get_counts())
    time.sleep(0.1)
