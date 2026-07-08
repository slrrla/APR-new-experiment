from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import AerSimulator

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

for i in range(8, 12):
    qc.h(qr[i])

mcx = XGate().control(4, ctrl_state='1111')
qc.append(mcx, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

for i in range(36):
    qc.measure(qr[i], cr[i])

# Optional drawing
qc.draw(output='mpl', filename='out')

backend_sim = AerSimulator()
tqc = transpile(qc, backend_sim)
job_sim = backend_sim.run(tqc, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts(tqc)

res = list(counts.keys())
print(res)
