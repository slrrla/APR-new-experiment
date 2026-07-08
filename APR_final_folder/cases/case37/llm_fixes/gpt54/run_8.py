for job in job_list:
      job_list.remove(job)
  

from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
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

backend = Aer.get_backend("aer_simulator")

job_list = []
for qc in qc_list:
    tqc = transpile(qc, backend)
    job = backend.run(tqc, shots=1024)
    job_list.append(job)

for job in job_list:
    result = job.result()
    print(result.get_counts())