from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put the control qubits into superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-controlled X with qubits 8,9,10,11 as controls and 4 as target
mcx = XGate().control(4, ctrl_state="1111")
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits
for i in range(36):
    qc.measure(qr[i], cr[i])

# Run simulation
backend_sim = AerSimulator()
job_sim = backend_sim.run(qc, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()

res = list(counts.keys())
print(res)
