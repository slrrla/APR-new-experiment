from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import Aer

# Create registers
qr = QuantumRegister(2, name='qreg')
cr = ClassicalRegister(2, name='creg')
qc = QuantumCircuit(qr, cr)

# Apply Hadamard to both qubits
qc.h(qr)

# Measure explicitly into the existing classical register
qc.measure(qr, cr)

# Run on Aer qasm simulator
backend = Aer.get_backend('qasm_simulator')
result = backend.run(qc, shots=1024).result()

print(result.get_counts())


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qr = QuantumRegister(2, 'qreg')
cr = ClassicalRegister(2, 'creg')
qc = QuantumCircuit(qr, cr)
qc.h(qr)
qc.measure(qr, cr)

backend = AerSimulator()
result = backend.run(qc, shots=1024).result()
print(result.get_counts())