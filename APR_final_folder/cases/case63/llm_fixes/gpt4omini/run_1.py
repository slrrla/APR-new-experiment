from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit import execute, Aer

qr = QuantumRegister(1, "q")
cr0 = ClassicalRegister(4, "c0")
cr1 = ClassicalRegister(4, "c1")
ref = QuantumCircuit(qr, cr0, cr1)

ref.x(qr[0])  # Apply X gate to the quantum register
ref.x(qr[0]).c_if(cr1, 4)  # Correct usage will be with specific classical bit
ref.measure(qr[0], cr0[0])  # Measure the quantum register into the classical register

# Specify a conditional operation on the classical bit
ref.x(qr[0]).c_if(cr1[0], 1)  # Example: apply X if the first classical bit of cr1 is 1

backend = Aer.get_backend('qasm_simulator')
counts = execute(ref, backend).result().get_counts()
print(counts)