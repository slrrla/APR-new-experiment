from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

qc = QuantumCircuit(qr, cr0, cr1)

# Prepare |1>
qc.x(qr[0])

# Measure into the classical register used for the condition
qc.measure(qr[0], cr1[0])

# Apply conditional X based on the measured value in cr1
qc.x(qr[0]).c_if(cr1, 1)

# Optional: measure final state into another register for inspection
qc.measure(qr[0], cr0[0])

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)