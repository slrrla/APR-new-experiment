from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import execute, Aer

# Initialize quantum and classical registers
qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

# Create quantum circuit
ref = QuantumCircuit(qr, cr0, cr1)

# Apply X gate to the quantum register
ref.x(qr[0])

# Measure the quantum register into classical register cr0
ref.measure(qr[0], cr0[0])

# Conditional operation based on a specific classical bit
ref.x(qr[0]).c_if(cr1, 4)

# Execute the circuit on the qasm simulator
backend = Aer.get_backend('qasm_simulator')
counts = execute(ref, backend).result().get_counts()
print(counts)