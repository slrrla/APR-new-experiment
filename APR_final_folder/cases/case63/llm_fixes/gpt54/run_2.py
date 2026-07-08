from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

ref.x(qr[0])
ref.measure(qr[0], cr1[2])      # store value so cr1 can equal 4 (0100)
ref.x(qr[0]).c_if(cr1, 4)
ref.measure(qr[0], cr0[0])

backend = Aer.get_backend("qasm_simulator")
compiled = transpile(ref, backend)
counts = backend.run(compiled).result().get_counts()
print(counts)
