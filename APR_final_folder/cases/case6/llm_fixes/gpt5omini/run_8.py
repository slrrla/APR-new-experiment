
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit.providers.aer import AerSimulator

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Prepare controls in superposition
for i in range(8, 12):
    qc.h(qr[i])

# Create a 4-controlled X (controls first, target last)
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits into all classical bits
qc.measure(qr, cr)

# Use AerSimulator (modern API)
backend = AerSimulator()
qc_t = transpile(qc, backend)
job = backend.run(qc_t, shots=1024)
result = job.result()
counts = result.get_counts()

# print outcomes
print(list(counts.keys()))
