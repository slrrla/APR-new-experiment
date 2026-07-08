from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

qc = QuantumCircuit(qr, cr0, cr1)

# Prepare the qubit
qc.x(qr[0])

# Measure into cr1 first so it can be used in the classical condition
qc.measure(qr[0], cr1[0])

# Apply conditional X based on the measured value in cr1
qc.x(qr[0]).c_if(cr1, 1)

# Final measurement into cr0
qc.measure(qr[0], cr0[0])

backend = AerSimulator()
result = backend.run(qc, shots=1024).result()
counts = result.get_counts()
print(counts)