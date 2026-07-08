from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import execute, Aer

# Create Quantum and Classical Registers
qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")

# Create Quantum Circuit
ref = QuantumCircuit(qr, cr0, cr1)

# Apply X gate to the qubit
ref.x(qr[0])

# Measure the qubit into cr0
ref.measure(qr[0], cr0[0])

# Use a conditional operation based on cr0 after measurement
ref.x(qr[0]).c_if(cr1, 4)

# Execute the circuit
backend = Aer.get_backend('qasm_simulator')
counts = execute(ref, backend).result().get_counts()

# Print the results
print(counts)