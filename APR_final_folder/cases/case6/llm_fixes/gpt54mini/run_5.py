from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit.circuit.library import XGate
from qiskit_aer import Aer
from qiskit import transpile

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

for i in range(8, 12):
    qc.h(i)

gate = XGate().control(num_ctrl_qubits=4)
qc.append(gate, [8, 9, 10, 11, 4])

qc.barrier()

for i in range(36):
    qc.measure(i, i)

# optional drawing
qc.draw(output='mpl', filename='out.png')

backend_sim = Aer.get_backend('aer_simulator')
tqc = transpile(qc, backend_sim)
job_sim = backend_sim.run(tqc, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()

res = list(counts.keys())
print(res)
