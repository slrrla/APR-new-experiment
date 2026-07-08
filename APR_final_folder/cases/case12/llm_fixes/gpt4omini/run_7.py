from qiskit import Aer, QuantumRegister, ClassicalRegister, QuantumCircuit, execute

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard gate to each qubit
qc.h(qr[0])
qc.h(qr[1])

qc.measure_all()

bkd = Aer.get_backend('qasm_simulator')
res = execute(qc, backend=bkd).result()
print(res.get_counts())