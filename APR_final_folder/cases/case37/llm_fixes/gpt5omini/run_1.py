
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer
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

backend = Aer.get_backend('qasm_simulator')
# submit one job per circuit
job_list = [backend.run(qc) for qc in qc_list]

# poll jobs safely by iterating over a copy; add a small sleep to avoid busy loop
while job_list:
    for job in job_list[:]:       # iterate over a copy so we can remove safey
        if job.done():            # preferred convenience method
            job_list.remove(job)
            print(job.result().get_counts())
    time.sleep(0.1)
