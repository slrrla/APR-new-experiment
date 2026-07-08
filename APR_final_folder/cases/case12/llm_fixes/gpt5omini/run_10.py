
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure(qr, cr)

backend = Aer.get_backend('qasm_simulator')
res = execute(qc, backend=backend).result()
print(res.get_counts())
