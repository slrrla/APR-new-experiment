from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile

n_qubits = 5
qc_list = []
for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, 'qr')
    cr = ClassicalRegister(n_qubits, 'cr')
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr[i], cr[i])  # Measure only the ith qubit into the ith classical bit
    qc_list.append(qc)

backend = Aer.get_backend('qasm_simulator')
qobj_list = [transpile(qc, backend) for qc in qc_list]  # Use transpile instead of compile
job_list = [backend.run(qobj) for qobj in qobj_list]

while job_list:
    for job in job_list:
        if job.status().name == 'DONE':  # Check job status correctly
            job_list.remove(job)
            print(job.result().get_counts())