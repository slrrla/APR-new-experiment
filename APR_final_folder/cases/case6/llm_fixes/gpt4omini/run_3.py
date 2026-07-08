from qiskit import *
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gates
for i in range(8, 12):
    qc.h(i)

# Define controlled X gate with 4 control qubits
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')

# Append the gate, correctly specifying the control and target qubits
qc.append(gate, [8, 9, 10, 11], [4])

qc.barrier()

# Measure all qubits
for i in range(36):
    qc.measure(i, i)

# Draw the circuit
qc.draw(output='mpl', filename='out')

# Execute the circuit on a simulator
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)

# Collect results
res = list(counts.keys())
print(res)