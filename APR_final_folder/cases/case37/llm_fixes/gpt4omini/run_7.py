from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile
from qiskit.providers.aer import AerSimulator

n_qubits = 5
qc_list = []
for i in range(n_qubits):
    qr = QuantumRegister(1)  # Create a single qubit register
    cr = ClassicalRegister(1)  # Create a single classical register
    qc = QuantumCircuit(qr, cr)
    qc.x(qr[0])  # Apply X gate to the only qubit in the circuit
    qc.measure(qr, cr)  # Measure the only qubit
    qc_list.append(qc)

backend = AerSimulator()  # Use AerSimulator
qobj_list = [transpile(qc, backend) for qc in qc_list]  # Use transpile instead of compile
job_list = [backend.run(qobj) for qobj in qobj_list]

results = []
while job_list:
    completed_jobs = []
    for job in job_list:
        if job.status().name == 'DONE':  # Check if job is done
            completed_jobs.append(job)
            results.append(job.result().get_counts())

    for job in completed_jobs:
        job_list.remove(job)

# Print results
for index, result in enumerate(results):
    print(f"Result of circuit {index}: {result}")