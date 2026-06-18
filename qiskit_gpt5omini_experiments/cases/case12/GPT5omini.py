from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure_all()

# Use the Aer provider; on modern installs use 'aer_simulator', on older installs 'qasm_simulator'
backend = Aer.get_backend('aer_simulator')  # replace with 'qasm_simulator' if your Aer version expects that
res = execute(qc, backend=backend, shots=1024).result()
print(res.get_counts())
