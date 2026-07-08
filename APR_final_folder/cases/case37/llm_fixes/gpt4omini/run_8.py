from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import Aer, transpile
from qiskit.providers.jobstatus import JOB_FINAL_STATES

n_qubits = 5
qc_list = []
# Create a single QuantumRegister and ClassicalRegister for the entire circuit
qr = QuantumRegister(n_qubits)
cr = ClassicalRegister(n_qubits)

# Create a single QuantumCircuit with the created registers
qc = QuantumCircuit(qr, cr)
for i in range(n_qubits):
    qc.x(qr[i])  # Apply X gate to each qubit
qc.measure(qr, cr)  # Measure all qubits at once

qc_list.append(qc)  # Append the single circuit to the list

backend = Aer.get_backend('qasm_simulator')
qobj = transpile(qc, backend)  # Transpile the single circuit
job = backend.run(qobj)  # Run the job

# Wait for the job to finish and print results
result = job.result()
print(result.get_counts())