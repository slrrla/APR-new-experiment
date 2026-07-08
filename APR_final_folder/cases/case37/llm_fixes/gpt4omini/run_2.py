from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile
from qiskit.providers.aer import AerSimulator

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
qobj_list = [transpile(qc, backend) for qc in qc_list]
job_list = [backend.run(qobj) for qobj in qobj_list]

# Collect results after all jobs are finished
results = []
for job in job_list:
    result = job.result()
    results.append(result.get_counts())

for counts in results:
    print(counts)