from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

# Registers
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8, 9, 10, 11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-controlled X on target qubit 4, activated when controls are 1111
mcx = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits
qc.measure(qr, cr)

# Optional drawing
qc.draw(output='mpl', filename='out')

# Use AerSimulator directly
backend = AerSimulator()
compiled = transpile(qc, backend)
job = backend.run(compiled, shots=1024)
result = job.result()
counts = result.get_counts()

print("Raw counts:")
print(counts)

# Decode bitstrings into qubit-order strings for easier interpretation
# Qiskit count keys are shown with c[35] ... c[0], so reverse for q[0] ... q[35]
decoded_counts = {bitstring[::-1]: count for bitstring, count in counts.items()}

print("\nDecoded counts (index 0 on the left corresponds to qubit/classical bit 0):")
for bitstring, count in sorted(decoded_counts.items()):
    print(f"{bitstring} : {count}")

# Show only the relevant bits q4, q8, q9, q10, q11
print("\nRelevant bits only: [q4, q8, q9, q10, q11]")
for bitstring, count in sorted(decoded_counts.items()):
    relevant = [bitstring[4], bitstring[8], bitstring[9], bitstring[10], bitstring[11]]
    print(f"{relevant} : {count}")