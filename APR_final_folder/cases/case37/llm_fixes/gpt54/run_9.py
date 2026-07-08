from qiskit_aer import Aer
  

  tqc = transpile(qc, backend)
  job = backend.run(tqc)
  

  from qiskit.providers.jobstatus import JobStatus
  if job.status() in {JobStatus.DONE, JobStatus.ERROR, JobStatus.CANCELLED}:
  

from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.jobstatus import JobStatus
from qiskit_aer import Aer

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

# Transpile each circuit for the backend, then submit
job_list = []
for qc in qc_list:
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=1024)
    job_list.append(job)

final_states = {JobStatus.DONE, JobStatus.ERROR, JobStatus.CANCELLED}

pending_jobs = list(job_list)
while pending_jobs:
    remaining = []
    for job in pending_jobs:
        status = job.status()
        if status in final_states:
            if status == JobStatus.DONE:
                print(job.result().get_counts())
            else:
                print(f"Job finished with status: {status}")
        else:
            remaining.append(job)
    pending_jobs = remaining


  result = backend.run(transpile(qc, backend)).result()
  print(result.get_counts())