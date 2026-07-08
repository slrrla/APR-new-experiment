from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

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

remaining_jobs = list(job_list)
while remaining_jobs:
    finished_jobs = []
    for job in remaining_jobs:
        if job.done():
            print(job.result().get_counts())
            finished_jobs.append(job)
    for job in finished_jobs:
        remaining_jobs.remove(job)
