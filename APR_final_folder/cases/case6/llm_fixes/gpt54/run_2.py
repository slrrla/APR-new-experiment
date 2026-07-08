from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.circuit.library import XGate
from qiskit_aer import Aer

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

for i in range(8, 12):
    qc.h(qr[i])

gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

for i in range(36):
    qc.measure(qr[i], cr[i])

# Optional: only if matplotlib is installed
# qc.draw(output='mpl', filename='out.png')

backend_sim = Aer.get_backend('qasm_simulator')
tqc = transpile(qc, backend_sim)
job_sim = backend_sim.run(tqc, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()

res = list(counts.keys())
print(res)
