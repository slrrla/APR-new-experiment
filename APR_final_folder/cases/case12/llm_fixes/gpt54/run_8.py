from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import Aer

# Create registers
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

# Apply gates
qc.h(qr)

# Measure explicitly into the existing classical register
qc.measure(qr, cr)

# Run on simulator
backend = Aer.get_backend('qasm_simulator')
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()

print(result.get_counts())