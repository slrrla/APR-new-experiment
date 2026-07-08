from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer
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

backend = Aer.get_backend("qasm_simulator")

# Transpile circuits for the backend
tqc_list = transpile(qc_list, backend)

# Submit jobs
job_list = [backend.run(tqc) for tqc in tqc_list]

# Poll until all jobs finish
remaining = set(job_list)
while remaining:
    finished = set()
    for job in remaining:
        status = job.status()
        if status in (JobStatus.DONE, JobStatus.ERROR, JobStatus.CANCELLED):
            finished.add(job)

    for job in finished:
        remaining.remove(job)
        if job.status() == JobStatus.DONE:
            print(job.result().get_counts())
        else:
            print(f"Job ended with status: {job.status()}")

    time.sleep(0.1)
