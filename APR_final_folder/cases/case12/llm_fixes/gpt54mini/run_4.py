from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

qc.h(qr)
qc.measure(qr, cr)

backend = AerSimulator()
result = backend.run(qc).result()
print(result.get_counts())
