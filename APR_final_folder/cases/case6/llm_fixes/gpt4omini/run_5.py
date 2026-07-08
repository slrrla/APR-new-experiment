from qiskit import *
from qiskit.circuit.library import XGate

# Define quantum and classical registers
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')

# Create a quantum circuit
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates to qubits 8 to 11
for i in range(8, 12):
    qc.h(i)

# Create a controlled-X gate with 4 control qubits, using qubit 12 as the target
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')

# Append the controlled-X gate
qc.append(gate, [8, 9, 10, 11] + [12])

# Add a barrier for clarity in the circuit
qc.barrier()

# Measure all qubits
for i in range(36):
    qc.measure(i, i)

# Draw the circuit
qc.draw(output='mpl', filename='out')

# Execute the circuit on the QASM simulator
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()

# Get the counts of the measurement results
counts = result_sim.get_counts(qc)

# Prepare results for output
res = []
for i in counts.keys():
    res.append(i)

# Print the results
print(res)