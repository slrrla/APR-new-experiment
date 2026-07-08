from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer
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

backend = Aer.get_backend('qasm_simulator')

transpiled_circuits = transpile(qc_list, backend=backend)
job_list = [backend.run(circ) for circ in transpiled_circuits]

remaining_jobs = list(job_list)
while remaining_jobs:
    for job in remaining_jobs[:]:
        if job.status() in {JobStatus.DONE, JobStatus.ERROR, JobStatus.CANCELLED}:
            remaining_jobs.remove(job)
            if job.status() == JobStatus.DONE:
                print(job.result().get_counts())
            else:
                print(f"Job finished with status: {job.status()}")
