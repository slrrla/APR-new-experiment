from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.providers.jobstatus import JobStatus

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qc = QuantumCircuit(n_qubits, n_qubits)
    qc.x(i)
    qc.measure(range(n_qubits), range(n_qubits))
    qc_list.append(qc)

backend = AerSimulator()
transpiled_qcs = transpile(qc_list, backend=backend)

job_list = [backend.run(qc) for qc in transpiled_qcs]

while job_list:
    remaining_jobs = []
    for job in job_list:
        if job.status() in JobStatus.TERMINAL_STATES:
            print(job.result().get_counts())
        else:
            remaining_jobs.append(job)
    job_list = remaining_jobs
