from qiskit import *
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr[0])  # Apply Hadamard gate to the first qubit
qc.h(qr[1])  # Apply Hadamard gate to the second qubit
qc.measure(qr, cr)  # Measure each qubit into the corresponding classical register

bkd = Aer.get_backend('qasm_simulator')
res = execute(qc, backend=bkd).result()
print(res.get_counts())
