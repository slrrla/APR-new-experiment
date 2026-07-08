from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile
from qiskit.providers.aer import AerSimulator
from qiskit.providers.jobstatus import JOB_FINAL_STATES

n_qubits = 5
qc_list = []

# Create a single QuantumRegister and ClassicalRegister for all circuits
qr = QuantumRegister(n_qubits)
cr = ClassicalRegister(n_qubits)

for i in range(n_qubits):
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = AerSimulator()  # Use AerSimulator instead of using Aer.get_backend('qasm_simulator')
qobj_list = [transpile(qc, backend) for qc in qc_list]
job_list = [backend.run(qobj) for qobj in qobj_list]

# Using a while loop to check job status
while job_list:
    for job in job_list[:]:  # Iterate over a copy of job_list
        if job.status() in JOB_FINAL_STATES:
            job_list.remove(job)
            print(job.result().get_counts())