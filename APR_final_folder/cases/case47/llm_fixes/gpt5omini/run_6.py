from qiskit import Aer, execute, QuantumRegister, ClassicalRegister, QuantumCircuit

n = 3
qr = QuantumRegister(n, "q")
cr = ClassicalRegister(n, "c")
qc = QuantumCircuit(qr, cr, name="circuit")

qc.x(qr[0])
# measure qubits into classical bits using register objects (clear mapping)
qc.measure([qr[1], qr[0], qr[2]], [cr[1], cr[0], cr[2]])

sim = Aer.get_backend("aer_simulator")
result = execute(qc, sim, shots=1).result()
print("counts =", result.get_counts())
