
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer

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
job_list = [backend.run(qc) for qc in qc_list]

# Iterate over a copy of job_list so removals don't interfere with iteration.
while job_list:
    for job in job_list[:]:          # NOTE: iterate over a shallow copy
        # use job.done() which is stable across versions; alternatively check status()
        if job.done():
            job_list.remove(job)
            print(job.result().get_counts())
