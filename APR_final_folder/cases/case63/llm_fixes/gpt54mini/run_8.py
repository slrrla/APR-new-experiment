from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qr = QuantumRegister(1, "q")
cr = ClassicalRegister(1, "c")
qc = QuantumCircuit(qr, cr)

# Prepare the qubit
qc.x(qr[0])

# Measure into the classical bit used for conditioning
qc.measure(qr[0], cr[0])

# Apply conditional X if measured value is 1
qc.x(qr[0]).c_if(cr, 1)

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
counts = result.get_counts()

print(counts)