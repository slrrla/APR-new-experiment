from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.providers.jobstatus import JobStatus

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, "q")
    cr = ClassicalRegister(n_qubits, "c")
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = Aer.get_backend("qasm_simulator")

# Transpile circuits for the backend
tqc_list = transpile(qc_list, backend)

# Submit jobs
job_list = [backend.run(tqc) for tqc in tqc_list]

# Poll until all jobs are done, without mutating the list during iteration
remaining_jobs = job_list.copy()
while remaining_jobs:
    for job in remaining_jobs[:]:
        if job.status() in (JobStatus.DONE, JobStatus.CANCELLED, JobStatus.ERROR):
            print(job.result().get_counts())
            remaining_jobs.remove(job)