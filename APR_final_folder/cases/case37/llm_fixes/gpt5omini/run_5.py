from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, transpile
from qiskit.providers.jobstatus import JobStatus
import time

n_qubits = 5
qc_list = []
for i in range(n_qubits):
    qr = QuantumRegister(n_qubits)
    cr = ClassicalRegister(n_qubits)
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = Aer.get_backend('qasm_simulator')

# transpile the list of circuits for the backend
transpiled = transpile(qc_list, backend)

# run all circuits in one job
job = backend.run(transpiled, shots=1024)

# wait for job to finish (polling with sleep)
while job.status() not in {JobStatus.DONE, JobStatus.CANCELLED, JobStatus.ERROR}:
    time.sleep(0.1)

result = job.result()
# get_counts(index) returns counts for each circuit in the job
for idx in range(len(qc_list)):
    print(result.get_counts(idx))
