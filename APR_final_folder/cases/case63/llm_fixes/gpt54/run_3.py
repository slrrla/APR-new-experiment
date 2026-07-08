from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(1, "c0")
cr1 = ClassicalRegister(1, "c1")

qc = QuantumCircuit(qr, cr0, cr1)

qc.x(qr[0])
qc.measure(qr[0], cr1[0])
qc.x(qr[0]).c_if(cr1, 1)
qc.measure(qr[0], cr0[0])

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()
print(counts)
