from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer
from qiskit.providers.jobstatus import JOB_FINAL_STATES
import time

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, "q")
    cr = ClassicalRegister(n_qubits, "c")
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = Aer.get_backend("aer_simulator")

# Transpile each circuit for the backend, then submit
job_list = [backend.run(transpile(qc, backend), shots=1024) for qc in qc_list]

# Safe polling loop: do not modify the list while iterating over it
pending_jobs = list(job_list)

while pending_jobs:
    finished = []
    for job in pending_jobs:
        status = job.status()
        if status in JOB_FINAL_STATES:
            print(job.result().get_counts())
            finished.append(job)

    pending_jobs = [job for job in pending_jobs if job not in finished]

    if pending_jobs:
        time.sleep(0.1)


  result = backend.run(transpile(qc, backend), shots=1024).result()
  print(result.get_counts())