
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, "cr")
qc = QuantumCircuit(qr, cr)

# Put qubits 8..11 into superposition
for i in range(8, 12):
    qc.h(qr[i])

# Create a 4-control X (controls: qr[8],qr[9],qr[10],qr[11]; target: qr[4]).
# Use integer ctrl_state (0b1111 == 15) for clarity.
gate = XGate().control(num_ctrl_qubits=4, ctrl_state=0b1111)
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# Measure all qubits into the corresponding classical bits
for i in range(36):
    qc.measure(qr[i], cr[i])

# Draw (requires matplotlib if you want a figure file)
qc.draw(output='mpl', filename='out')

# Use Aer simulator (must be imported)
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts()   # no need to pass qc here
res = list(counts.keys())
print(res)
