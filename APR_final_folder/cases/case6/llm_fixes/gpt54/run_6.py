from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

# Registers
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8,9,10,11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-controlled X on target qubit 4, active when controls are 1111
mcx = XGate().control(num_ctrl_qubits=4, ctrl_state="1111")
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits
qc.measure(qr, cr)

# Optional drawing
qc.draw(output="mpl", filename="out")

# Simulate
backend = AerSimulator()
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()

# Print raw counts
print("Raw counts:")
for bitstring, count in sorted(counts.items()):
    print(bitstring, count)

# Helper: decode bitstring into qubit-indexed values
def bitstring_to_qubit_map(bitstring):
    # Rightmost character is classical bit 0, which stores qubit 0 here
    return {i: int(bitstring[::-1][i]) for i in range(len(bitstring))}

print("\nDecoded nonzero qubits per outcome:")
for bitstring in sorted(counts):
    qubits = bitstring_to_qubit_map(bitstring)
    active = [i for i, v in qubits.items() if v == 1]
    print(f"{bitstring} -> qubits with value 1: {active}")