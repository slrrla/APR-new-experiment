from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import Aer

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

ghz = QuantumCircuit(qr, cr)
ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])

# Separate circuit for statevector simulation: no measurement
ghz_sv = QuantumCircuit(qr)
ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

backend = Aer.get_backend('statevector_simulator')
compiled = transpile(ghz_sv, backend)
result = backend.run(compiled).result()
print(result.get_statevector())
