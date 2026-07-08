from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

# Create registers and circuit
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8, 9, 10, 11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-controlled X on target qubit 4
mcx_gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(mcx_gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits
qc.measure(qr, cr)

# Optional drawing; comment out if matplotlib is not installed
# qc.draw(output='mpl', filename='out.png')

# Use modern Aer simulator API
backend = AerSimulator()
compiled = transpile(qc, backend)
job = backend.run(compiled, shots=1024)
result = job.result()

counts = result.get_counts()
res = list(counts.keys())

print(res)
print(counts)