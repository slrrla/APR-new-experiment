
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure_all()

backend = Aer.get_backend('qasm_simulator')   # or 'aer_simulator' on newer Aer
res = execute(qc, backend=backend, shots=1024).result()
print(res.get_counts())
