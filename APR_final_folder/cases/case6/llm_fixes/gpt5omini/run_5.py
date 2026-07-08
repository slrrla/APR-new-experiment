
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.circuit.library import XGate
from qiskit.providers.aer import AerSimulator  # explicit AerSimulator import

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# Put qubits 8..11 into H (controls in superposition)
for i in range(8, 12):
    qc.h(qr[i])

# Build a 4-control X (i.e., a C^4-X). Use explicit qubit objects for qargs.
controlled_x = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qargs = [qr[8], qr[9], qr[10], qr[11], qr[4]]  # controls first, then target
qc.append(controlled_x, qargs)

qc.barrier()

# Measure all qubits into corresponding classical bits
for i in range(36):
    qc.measure(qr[i], cr[i])

# Use AerSimulator and the .run() API
backend_sim = AerSimulator()
job = backend_sim.run(qc, shots=1024)
result_sim = job.result()
counts = result_sim.get_counts(qc)

res = list(counts.keys())
print(res)
