from qiskit import *
from qiskit_aer import AerSimulator

from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates
for i in range(8, 12):
    qc.h(i)

# Create controlled XGate with 4 control qubits
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(gate, [8, 9, 10, 11] + [4])

qc.barrier()

# Measure all qubits
for i in range(36):
    qc.measure(i, i)

# Draw the circuit
qc.draw(output='mpl', filename='out')

# Get the QASM simulator backend
backend_sim = Aer.get_backend('qasm_simulator')

# Transpile the circuit before execution
transpiled_circuit = transpile(qc, backend=backend_sim)

# Execute the circuit
job_sim = backend_sim.run(transpiled_circuit, shots=1024)
result_sim = job_sim.result()

# Get counts and print results
counts = result_sim.get_counts(transpiled_circuit)
res = list(counts.keys())
print(res)