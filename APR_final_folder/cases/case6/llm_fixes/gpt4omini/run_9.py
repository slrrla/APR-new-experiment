from qiskit import *
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates on qubits 8 through 11
for i in range(8, 12):
    qc.h(i)

# Create a controlled X gate with 4 control qubits
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')

# Append the controlled X gate to the quantum circuit using the correct target qubit
qc.append(gate, [8, 9, 10, 11] + [12])  # Changed to use 12 as the target qubit

qc.barrier()

# Measure all qubits
for i in range(36):
    qc.measure(i, i)

qc.draw(output='mpl', filename='out')

# Execute the circuit on a simulator backend
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()

# Get and print the counts
counts = result_sim.get_counts(qc)
res = []
for i in counts.keys():
    res.append(i)
print(res)