from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Prepare control qubits in superposition
for i in range(8, 12):
    qc.h(qr[i])

# 4-control X with qubit 4 as the target
mcx = XGate().control(num_ctrl_qubits=4)
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

for i in range(36):
    qc.measure(qr[i], cr[i])

backend_sim = AerSimulator()
qc_t = transpile(qc, backend_sim)
job_sim = backend_sim.run(qc_t, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()

res = list(counts.keys())
print(res)
