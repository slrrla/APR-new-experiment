from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

ref = QuantumCircuit(qr, cr0, cr1)

ref.x(qr[0])

# This condition will never be true unless cr1 is assigned a value during the circuit.
# If you intend to condition on a measured result, measure into cr1 first.
ref.measure(qr[0], cr1[0])
ref.x(qr[0]).c_if(cr1, 4)

ref.measure(qr[0], cr0[0])

backend = AerSimulator()
compiled = transpile(ref, backend)
result = backend.run(compiled, shots=1024).result()
counts = result.get_counts()

print(counts)
