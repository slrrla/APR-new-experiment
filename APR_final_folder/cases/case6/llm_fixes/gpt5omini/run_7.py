
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, transpile
from qiskit.circuit.library import XGate

# registers and circuit
qr = QuantumRegister(36, "qr")
cr = ClassicalRegister(36, 'cr')
qc = QuantumCircuit(qr, cr)

# prepare H on qubits 8..11
for i in range(8, 12):
    qc.h(qr[i])

# 4-control X gate (controls first, then target)
ctrl_x = XGate().control(4, ctrl_state='1111')

# append using Qubit objects (controls then target)
qc.append(ctrl_x, [qr[8], qr[9], qr[10], qr[11], qr[4]])

qc.barrier()

# measurements (use register references)
for i in range(36):
    qc.measure(qr[i], cr[i])

# draw (requires matplotlib)
qc.draw(output='mpl', filename='out')

# run on qasm simulator (use transpile + backend.run on modern Qiskit; execute also works on some versions)
backend = Aer.get_backend('qasm_simulator')
tqc = transpile(qc, backend)
# If using Aer backend.run (newer API):
job = backend.run(tqc, shots=1024)
result = job.result()
counts = result.get_counts()
print(list(counts.keys()))
