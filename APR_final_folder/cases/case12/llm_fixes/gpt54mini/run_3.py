from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

qc.h(qr)
qc.measure(qr, cr)

bkd = Aer.get_backend('qasm_simulator')
compiled = transpile(qc, bkd)
res = bkd.run(compiled).result()
print(res.get_counts())
