from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

# Registers
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8,9,10,11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-controlled X: controls = 8,9,10,11 ; target = 4
mcx = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits into same-index classical bits
qc.measure(qr, cr)

# Optional drawing
# qc.draw(output='mpl', filename='out')

# Simulate
backend = AerSimulator()
tqc = transpile(qc, backend)
job = backend.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()

print("Raw counts:")
print(counts)

# If you want to inspect bitstrings in qubit-index order q[0]..q[35],
# reverse each returned count key.
counts_qindex_order = {bitstring[::-1]: c for bitstring, c in counts.items()}

print("\nCounts in qubit-index order (q[0]..q[35]):")
print(counts_qindex_order)

# If you only want the observed states:
observed_states = list(counts.keys())
print("\nObserved states in Qiskit display order (c[35]..c[0]):")
print(observed_states)

observed_states_qindex = [s[::-1] for s in observed_states]
print("\nObserved states in qubit-index order (q[0]..q[35]):")
print(observed_states_qindex)