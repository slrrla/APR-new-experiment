
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure_all()

backend = AerSimulator()
res = execute(qc, backend=backend).result()
print(res.get_counts())
