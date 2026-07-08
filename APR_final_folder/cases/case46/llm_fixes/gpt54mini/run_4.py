from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer
from qiskit import transpile

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier()
ghz.measure(qr, cr)

print(ghz.draw())

backend = Aer.get_backend('aer_simulator')
tqc = transpile(ghz, backend)
result = backend.run(tqc, shots=1024).result()
print(result.get_counts())
