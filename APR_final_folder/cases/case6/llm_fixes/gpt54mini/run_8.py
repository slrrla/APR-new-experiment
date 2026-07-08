from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.circuit.library import XGate
from qiskit import transpile

# Create quantum and classical registers
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates
for i in range(8, 12):
    qc.h(i)

# Create a controlled XGate with 4 control qubits and one target
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(gate, [8, 9, 10, 11] + [4])  # Ensure the target qubit is valid

qc.barrier()

# Measurement
for i in range(36):
    qc.measure(i, i)

qc.draw(output='mpl', filename='out')

# Use the AerSimulator backend
backend_sim = AerSimulator()  # Updated to use AerSimulator directly

# Transpile the circuit before running
transpiled_circuit = transpile(qc, backend=backend_sim)
job_sim = backend_sim.run(transpiled_circuit, shots=1024)

# Retrieve results
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)

# Prepare results for output
res = list(counts.keys())
print(res)