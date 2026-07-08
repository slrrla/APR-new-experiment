from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

qc.h(qr)
qc.measure(qr, cr)

backend = Aer.get_backend('qasm_simulator')
tqc = transpile(qc, backend)
result = backend.run(tqc).result()

print(result.get_counts())
