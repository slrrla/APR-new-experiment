from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(1, "c0")
cr1 = ClassicalRegister(1, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

ref.x(qr[0])
ref.measure(qr[0], cr1[0])
ref.x(qr[0]).c_if(cr1, 1)
ref.measure(qr[0], cr0[0])

backend = AerSimulator()
result = backend.run(ref).result()
counts = result.get_counts()
print(counts)
