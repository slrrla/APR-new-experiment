from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(5, 'qr')
cr = ClassicalRegister(5, 'cr')

ghz_meas = QuantumCircuit(qr, cr)
ghz_meas.h(qr[0])
ghz_meas.cx(qr[0], qr[1])
ghz_meas.cx(qr[1], qr[2])
ghz_meas.cx(qr[2], qr[3])
ghz_meas.cx(qr[3], qr[4])
ghz_meas.barrier(qr)
ghz_meas.measure(qr, cr)

qasm_backend = Aer.get_backend('qasm_simulator')
tqc = transpile(ghz_meas, qasm_backend)
result = qasm_backend.run(tqc, shots=1024).result()
print(result.get_counts())
