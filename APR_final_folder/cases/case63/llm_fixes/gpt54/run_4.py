from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(1, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

ref.x(qr[0])
ref.x(qr[0])
ref.measure(qr[0], cr0[0])

backend = AerSimulator()
tqc = transpile(ref, backend)
counts = backend.run(tqc, shots=1024).result().get_counts()
print(counts)
