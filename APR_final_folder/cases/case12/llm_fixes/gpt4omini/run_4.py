from qiskit import *
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard to both qubits individually
qc.h(qr[0])
qc.h(qr[1])

# Measure all qubits
qc.measure_all()

# Execute the circuit
bkd = Aer.get_backend('qasm_simulator')
res = execute(qc, backend=bkd).result()
print(res.get_counts())