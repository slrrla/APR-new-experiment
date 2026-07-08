from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

circ = QuantumCircuit(qr, cr0, cr1)
circ.x(qr[0])
circ.measure(qr[0], cr1[0])
circ.x(qr[0]).c_if(cr1, 1)
circ.measure(qr[0], cr0[0])

backend = AerSimulator()
result = backend.run(circ, shots=1024).result()
counts = result.get_counts()

print(counts)
