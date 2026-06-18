from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, compile
from qiskit.providers.aer import AerSimulator
from qiskit.providers.jobstatus import JobStatus

n_qubits = 5
qc_list = []
for i in range(n_qubits):
    qr = QuantumRegister(n_qubits)
    cr = ClassicalRegister(n_qubits)
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = AerSimulator()  # Updated to AerSimulator for consistency
qobj_list = [compile(qc, backend) for qc in qc_list]
job_list = [backend.run(qobj) for qobj in qobj_list]

while job_list:
    completed_jobs = []
    for job in job_list:
        if job.status() in JobStatus.final_states():
            completed_jobs.append(job)
            print(job.result().get_counts())

    # Remove completed jobs
    job_list = [job for job in job_list if job not in completed_jobs]
