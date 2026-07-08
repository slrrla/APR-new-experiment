from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

# One qubit and one 1-bit classical register for the measurement result
qr = QuantumRegister(1, "q")
cr = ClassicalRegister(1, "c")
qc = QuantumCircuit(qr, cr)

# Prepare |1>
qc.x(qr[0])

# Measure into the same classical register used for conditioning
qc.measure(qr[0], cr[0])

# Apply X conditionally on the measured value (1)
qc.x(qr[0]).c_if(cr, 1)

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)