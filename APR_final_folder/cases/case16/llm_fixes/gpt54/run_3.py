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
ghz.barrier(qr)

# Create a copy without measurement for statevector simulation
ghz_sv = QuantumCircuit(qr)
ghz_sv.h(qr[0])
ghz_sv.cx(qr[0], qr[1])
ghz_sv.cx(qr[1], qr[2])
ghz_sv.cx(qr[2], qr[3])
ghz_sv.cx(qr[3], qr[4])

backend = Aer.get_backend('statevector_simulator')
tqc = transpile(ghz_sv, backend)
result = backend.run(tqc).result()
print(result.get_statevector())
