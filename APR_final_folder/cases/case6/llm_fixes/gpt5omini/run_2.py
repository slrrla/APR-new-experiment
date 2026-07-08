
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# put controls (qubits 8..11) into superposition
for i in range(8, 12):
    qc.h(qr[i])

# build a 4-controlled X (controls: 8,9,10,11; target: 4)
gate = XGate().control(num_ctrl_qubits=4, ctrl_state='1111')
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# measure all qubits into corresponding classical bits
for i in range(36):
    qc.measure(qr[i], cr[i])

# draw (optional)
qc.draw(output='mpl', filename='out')

# simulate
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()
res = list(counts.keys())
print(res)
