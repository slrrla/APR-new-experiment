from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile
from qiskit.providers.aer import AerSimulator

n_qubits = 5
qr = QuantumRegister(n_qubits)
cr = ClassicalRegister(n_qubits)
qc_list = []

for i in range(n_qubits):
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr[i], cr[i])  # Measure each qubit to its classical bit
    qc_list.append(qc)

backend = AerSimulator()
qobj_list = [transpile(qc, backend) for qc in qc_list]
job_list = [backend.run(qobj) for qobj in qobj_list]

# Using a separate list to store job results
results = []
while job_list:
    for job in job_list[:]:  # Creating a copy of the list to iterate over
        if job.status() in job.job_final_states():
            job_list.remove(job)
            results.append(job.result().get_counts())
            print(results[-1])