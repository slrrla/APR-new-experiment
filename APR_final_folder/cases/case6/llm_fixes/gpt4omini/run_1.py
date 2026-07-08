from qiskit import *
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates to qubits 8 to 11
for i in range(8, 12):
    qc.h(i)

# Create a controlled-X gate with 4 control qubits
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')

# Append the controlled-X gate with correct qubit indices
qc.append(gate, [8, 9, 10, 11] + [4])

# Add a barrier
qc.barrier()

# Measure each qubit into the classical register
for i in range(36):
    qc.measure(i, i)

# Draw the circuit
qc.draw(output='mpl', filename='out')

# Execute the circuit on the qasm simulator
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()

# Get the counts of the results
counts = result_sim.get_counts(qc)
res = []
for i in counts.keys():
    res.append(i)

# Print the results
print(res)