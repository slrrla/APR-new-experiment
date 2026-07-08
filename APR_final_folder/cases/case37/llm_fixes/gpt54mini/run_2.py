from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.providers.jobstatus import JobStatus

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, 'q')
    cr = ClassicalRegister(n_qubits, 'c')
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = AerSimulator()
transpiled_circuits = transpile(qc_list, backend)
jobs = [backend.run(circ) for circ in transpiled_circuits]

remaining = jobs[:]
while remaining:
    for job in remaining[:]:
        if job.status() in {JobStatus.DONE, JobStatus.CANCELLED, JobStatus.ERROR}:
            remaining.remove(job)
            if job.status() == JobStatus.DONE:
                print(job.result().get_counts())
