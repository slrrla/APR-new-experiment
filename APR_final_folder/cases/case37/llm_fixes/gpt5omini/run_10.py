
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
import time
from qiskit.providers.jobstatus import JOB_FINAL_STATES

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
# submit jobs
job_list = [execute(qc, backend) for qc in qc_list]

# poll jobs, iterating over a copy to allow safe removals
while job_list:
    for job in job_list[:]:        # iterate over a shallow copy
        if job.status() in JOB_FINAL_STATES:
            job_list.remove(job)
            print(job.result().get_counts())
    time.sleep(0.1)               # avoid busy-waiting
