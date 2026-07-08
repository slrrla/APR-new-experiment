from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

# Create registers
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8,9,10,11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-controlled X on target qubit 4, active when controls are all |1>
mcx = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits to matching classical bits
qc.measure(qr, cr)

# Optional drawing
# qc.draw(output="mpl", filename="out")

# Use AerSimulator consistently
backend = AerSimulator()
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()

print("Raw counts (Qiskit bitstring order: c35 ... c0):")
for bitstring, count in counts.items():
    print(bitstring, count)

print("\nDecoded by qubit index order (q0 ... q35):")
for bitstring, count in counts.items():
    q_order = bitstring[::-1]  # reverse so index matches qubit/classical index
    ones = [i for i, b in enumerate(q_order) if b == "1"]
    print(f"{q_order}  count={count}  ones_at_qubits={ones}")