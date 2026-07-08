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

job_list = []
for qc in qc_list:
    tqc = transpile(qc, backend)
    job = backend.run(tqc)
    job_list.append(job)

while job_list:
    remaining_jobs = []
    for job in job_list:
        status = job.status()
        if status in {JobStatus.DONE, JobStatus.CANCELLED, JobStatus.ERROR}:
            if status == JobStatus.DONE:
                print(job.result().get_counts())
        else:
            remaining_jobs.append(job)
    job_list = remaining_jobs
    if job_list:
        time.sleep(0.1)
