from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(1, "c0")

qc = QuantumCircuit(qr, cr0)

# Prepare the qubit
qc.x(qr[0])

# Measure into the classical bit that will be used for conditioning
qc.measure(qr[0], cr0[0])

# Conditionally apply X if the measured value is 1
qc.x(qr[0]).c_if(cr0, 1)

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)