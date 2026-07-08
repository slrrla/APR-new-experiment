
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute
from qiskit.circuit.library import XGate

qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# prepare the 4 control qubits in superposition
for i in range(8, 12):
    qc.h(qr[i])

# create a 4-control X (multi-controlled X) with ctrl_state '1111'
gate = XGate().control(4, ctrl_state='1111')

# append with explicit qubit objects: controls first, then target
qc.append(gate, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# measure all qubits into corresponding classical bits
for i in range(36):
    qc.measure(qr[i], cr[i])

# draw (give a filename with extension)
qc.draw(output='mpl', filename='out.png')

# run simulation
backend_sim = Aer.get_backend('qasm_simulator')
job_sim = execute(qc, backend_sim, shots=1024)
result_sim = job_sim.result()
counts = result_sim.get_counts(qc)
res = list(counts.keys())
print(res)
