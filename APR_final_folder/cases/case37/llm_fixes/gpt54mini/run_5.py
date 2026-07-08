from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits)
    cr = ClassicalRegister(n_qubits)
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = AerSimulator()
transpiled_circuits = transpile(qc_list, backend=backend)
jobs = [backend.run(circuit) for circuit in transpiled_circuits]

remaining_jobs = list(jobs)
while remaining_jobs:
    next_remaining = []
    for job in remaining_jobs:
        if job.status().name in ("DONE", "CANCELLED", "ERROR"):
            if job.status().name == "DONE":
                print(job.result().get_counts())
        else:
            next_remaining.append(job)
    remaining_jobs = next_remaining
