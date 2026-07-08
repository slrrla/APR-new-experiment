from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit_aer import Aer, AerSimulator
from qiskit.circuit.library import XGate

# Setup registers and circuit
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates
for i in range(8, 12):
    qc.h(i)

# Create a controlled X gate
gate = XGate().control(num_ctrl_qubits=4)
qc.append(gate, [4] + [8, 9, 10, 11])  # Control qubit first, then target qubits
qc.barrier()

# Measurement of all qubits
for i in range(36):
    qc.measure(i, i)

# Draw the circuit
qc.draw(output='mpl', filename='out')

# Set up the simulator backend
backend_sim = Aer.get_backend('qasm_simulator')

# Execute the circuit
job_sim = execute(qc, backend_sim, shots=1024)  # Use execute to run the circuit
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)

# Collect results
res = list(counts.keys())
print(res)