for job in job_list:
    if ...:
        job_list.remove(job)


from qiskit import QuantumCircuit, transpile
from qiskit.circuit import QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

n_qubits = 5
qc_list = []

for i in range(n_qubits):
    qr = QuantumRegister(n_qubits, "q")
    cr = ClassicalRegister(n_qubits, "c")
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[i])
    qc.measure(qr, cr)
    qc_list.append(qc)

backend = AerSimulator()

# Transpile all circuits for the simulator
tqc_list = transpile(qc_list, backend)

# Run all circuits in one job
job = backend.run(tqc_list)
result = job.result()

for i, qc in enumerate(tqc_list):
    print(f"Circuit {i}: {result.get_counts(qc)}")


  from qiskit.providers.jobstatus import JobStatus
  

  from qiskit import Aer
  backend = Aer.get_backend("qasm_simulator")