
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')
ghz = QuantumCircuit(qr, cr)

ghz.h(qr[0])
ghz.cx(qr[0], qr[1])
ghz.cx(qr[1], qr[2])
ghz.cx(qr[2], qr[3])
ghz.cx(qr[3], qr[4])
ghz.barrier(qr)
# Remove measurement when requesting a statevector
# ghz.measure(qr, cr)

print(ghz.draw())

backend = Aer.get_backend('statevector_simulator')
result = execute(ghz, backend).result()
statevec = result.get_statevector()
print(statevec)
