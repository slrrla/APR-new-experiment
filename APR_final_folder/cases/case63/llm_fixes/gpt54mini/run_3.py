from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

ref = QuantumCircuit(qr, cr0, cr1)

ref.x(qr[0])
ref.measure(qr[0], cr1[0])      # write a classical value into cr1
ref.x(qr[0]).c_if(cr1, 1)       # condition now depends on measured value

ref.measure(qr[0], cr0[0])

backend = AerSimulator()
tqc = transpile(ref, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)
